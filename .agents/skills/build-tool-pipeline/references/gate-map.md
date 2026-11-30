# Gate and Command Map

Open the section linked from the current stage or action. Replace placeholders
with tool-project-relative paths and retained evidence references. Run commands from
`tools/intent-tool-pipeline/` with `..\..\.venv\Scripts\python.exe` on Windows or
`../../.venv/bin/python` on POSIX. In examples, `<run-dir>` means
`workspace/build_runs/<project-id>`.

## Table of Contents

| Action | References |
| --- | --- |
| Bookkeeping | [State](#state-bookkeeping), [authority and delta](#authority-and-delta-checks), [bounce-backs](#record-a-bounce-back) |
| Role audit | [Legacy invocation](#legacy-semantic-invocation), [read-only explorer](#read-only-explorer-on-all-supported-controls), [assigned submission and registration](#selected-artifact-submission-and-registration) |
| Intake | [Authority](#intake-authority), [request mode](#select-a-request-mode), [revision baseline](#exact-baseline-revision), [prior local deltas](#carry-forward-unverified-local-deltas), [initialize](#initialize-and-validate-intake) |
| Advance | [Intake](#pass-intake-and-enter-contract), [contract](#pass-contract-and-enter-repository-analysis), [repository analysis](#pass-repository-analysis-and-enter-implementation), [implementation and tests](#run-tests-and-pass-implementation) |
| Verify | [Package and inspect](#package-and-inspect-the-candidate), [harness](#prepare-verification-evidence), [report and verdict](#produce-the-report-then-set-verification-status) |
| Route a verdict | [Selected rounds](#reserve-before-modification-complete-after-the-fresh-verdict), [selected evidence recovery](#recover-evidence-with-the-subject-unchanged), [threshold review](#stop-at-exhaustion-and-review-the-process), [legacy failure routing](#failure-routing), [release](#release-sequence) |
| Resume | [Validation and recovery](#resume-validation) |

## Global Rules

- Use `pipeline_ops.py --format json` when a result will be retained or parsed.
- Retain commands, JSON output and diagnostic codes. A nonzero result blocks
  the affected gate. An expected behavioral RED attempt may be recorded during
  implementation before production edits.
- Run `validate-run` before every advancement and after every Root-owned metadata edit.
- Use only the fixed default `30_execution/test_results.json` and
  `50_release/package_inspection.json` for the packaging and release checks
  that consume these files. The test result must identify a retained immutable
  `30_execution/test_attempts/<attempt-id>/test_results.json` record.

## State Bookkeeping

Use `update-state` for stage and gate status changes. It atomically increments the run-state artifact version and synchronizes the active self-reference.

Use `update-bounce-back` for [bounce-back creation and resolution](#record-a-bounce-back).
The command owns event IDs, status, validation and atomic state replacement.

Root may manually update only remaining Root-owned fields the control plane does
not expose: blockers, required approvals and the normalized build-request identity.
For a changed request, preserve prior bytes in `00_intake/history/`, increment its
version, retain original sources and recorded decisions, keep its consumed route,
and bind the new version/hash in `active_artifacts.build_request`. Treat request
and state replacement as one Root-owned operation with rollback on validation
failure. Never refresh hashes merely to bless unexplained drift; first resolve
the change and its authority. Subsequent contract adoption must cite the new identity.
Active semantic artifact references are owned by `finalize-semantic-return`
(legacy `persist-artifact`). For each allowed manual edit:

1. start from the latest validated state;
2. keep Root as the only writer;
3. increment `artifact.version` and `active_artifacts.run_state.version` together;
4. set a timezone-aware `artifact.updated_at`;
5. preserve prior events and records;
6. atomically replace the state file;
7. run `validate-run` immediately;
8. do not advance if validation fails.

`finalize-semantic-return` finishes the role boundary, archives a consumed semantic artifact before replacing it, enforces the next version, updates the active entry with hash/provenance, validates the whole run, and rolls all canonical/state bytes back on failure. Do not reproduce those steps manually. `role-boundary finish` plus `persist-artifact` remains available only for migration-compatible older orchestration.

### Record a bounce-back

When a role return pauses or redirects work, capture its exact role, invocation,
artifact version and result. Set the assignee, classification, affected stages
and evidence references, needed resolution, and retry target using the
[bounce-back contract](../../../../tools/intent-tool-pipeline/docs/contracts/README.md#bounce-back-trace).
Keep the semantic detail in the owning artifact. Apply the
[resolution procedure](../../../../tools/intent-tool-pipeline/docs/governance/Root_Delegation_and_Delta_Procedure_v0.3.md#3-bounce-back을-해결한다)
when resolving a role question. Gather the sources checked, exact question and
consequences, decision authority, changed basis, and next owner.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-bounce-back `
  --run-dir <run-dir> --action create --payload <create-event-file>

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-bounce-back `
  --run-dir <run-dir> --action resolve --payload <resolve-event-file>
```

Pass a JSON or YAML file path to `--payload`. Require `ok: true` and retain the
returned event ID. Create events with retry disabled. Before retrying, require a
resolved event with an allowed change in input, evidence, implementation or
decision. When the same question returns without a changed basis, isolate the
remaining decision before making another call.

### Authority and delta checks

For a material unresolved issue or change of authority, review
[impact and authority](../../../../tools/intent-tool-pipeline/docs/governance/Root_Delegation_and_Delta_Procedure_v0.3.md#4-중요도와-권한을-별도로-확인한다)
and [user-reserved choices](../../../../tools/intent-tool-pipeline/docs/governance/Root_Autonomy_Instruction_v0.3.md#중요도와-사용자-결정).
Root gathers available evidence before asking the user for a reserved decision
about behavior, scope, UX, a waiver, material risk or new external authority.
If an invocation would transmit an artifact beyond the current authority,
record artifact-specific approval before transmission.

Apply the [Intent Delta Check](../../../../tools/intent-tool-pipeline/docs/governance/Root_Delegation_and_Delta_Procedure_v0.3.md#5-intent-delta-check를-수행한다)
at intake, before initial contract readiness, before adopting a material
change, and before release. Compare each change with the previous valid basis
and cumulative behavior with the original user intent and explicit decisions.
Record the sources, difference, impact, authority, affected evidence and next
owner. When behavior or evidence changes, have the Contractor reevaluate
affected contract meaning and the Verifier reevaluate affected verdicts.

## Semantic Invocation Boundary

Use [current task binding](invocation.md#bind-the-current-task) for the named role
skill, adapter, original inputs, output identity and allowed paths. Before
starting the audit, confirm an eligible agent or a free slot. Where supported,
reuse a retained eligible agent for the same role through `followup_task`. Send
the new invocation, inputs and binding. Record why a new instance is needed
when reuse is unavailable. If dispatch fails and protected bytes change, start
a new invocation and baseline. For dispatch-bound work, follow the
[host evidence sequence](invocation.md#opt-in-and-retain-host-dispatch-evidence).

### Legacy semantic invocation

The following full-body return, read-only Contractor and Verifier probe
allowances apply to legacy boundary control "1.0" and supported historical calls.
Selected "1.1" or "1.2" runs use the next section instead. Neither procedure is required
for unrelated ordinary role use.

Before invoking Contractor, Verifier or a read-only explorer:

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json role-boundary start `
  --run-dir <run-dir> `
  --role <role> `
  --invocation-ref <unique-invocation-ref>
```

Retain `data.baseline_sha256` and invoke the role. For Contractor or Verifier, save the complete returned body at a separate Root-held repository path, not the canonical active path, and finalize it in one call:

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json finalize-semantic-return `
  --run-dir <run-dir> `
  --artifact <product_contract|verification_report> `
  --role <role> `
  --invocation-ref <same-invocation-ref> `
  --baseline-sha256 <start-result-baseline-sha256> `
  --source <root-held-returned-body-path>
```

Require `ok: true`, then run `validate-run` immediately. The command validates the role/artifact ownership pair, returned body and version, archives an active prior version, atomically replaces canonical bytes, updates `active_artifacts`, and restores the exact prior artifact and state bytes if any step fails. Its immutable failure journal is diagnostic evidence, never an activated semantic result.

### Read-only explorer on all supported controls

When repository analysis permits a read-only explorer, use the start command
above with `--role explorer` and the invocation reference. This invocation takes
neither `--artifact` nor `--review-event`. Retain the baseline digest before
assigning inspection. The explorer receives no write grant or submission path.
Finish with the same invocation and digest after it returns its findings:

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json role-boundary finish `
  --run-dir <run-dir> `
  --role explorer `
  --invocation-ref <same-invocation-ref> `
  --baseline-sha256 <start-result-baseline-sha256>
```

Legacy `product_contract_agent` and `explorer` have no allowed run writes. `independent_verifier` may write only `40_verification/probes/**`; a symlink or reparse-point escape is unauthorized. Any create, modify/overwrite, truncate, delete, or rename outside the role allowance produces `BOUNDARY_VIOLATION`, restores baseline `run_state.json` bytes if that file changed, and blocks artifact activation, gate PASS, and advancement. Resolve or contain the changed paths and use a new invocation reference; a later clean PASS becomes the latest role result.

## Selected artifact submission and registration

For control `1.2`, including the new-run default, these file/round rules also apply.
After start, give the specialist [assignment-entry.md](assignment-entry.md) and
the exact assignment identity. It loads mandatory procedures with
`load-role-assignment --view role`. Tell the agent to read stdout in memory.
Any verifier scratch files, including redirected output and browser profiles,
belong in its assigned probe directory. Use resolved absolute paths for browser
profiles and temporary directories so socket links still resolve there during audit.
Finalization validates the result binding. Current
procedure drift blocks forward mutations; replacement assignment and retained
receipt recovery follow the [binding recovery rules](../../../../tools/intent-tool-pipeline/docs/contracts/procedure-binding.md#recovery-clarification-from-implementation-review).

This section applies to runs with `control.semantic_role_boundary` of `1.1` or
`1.2`. See the [assignment and write-scope contract](../../../../tools/intent-tool-pipeline/docs/contracts/agent-artifact-protocol.md#assignment-inputs-and-exact-write-scope)
for exact transport fields.

Confirm effective assigned-file permissions before dispatch. A TOML edit or
earlier agent does not prove reload. Unmarked runs retain their recorded role
requirements. On dispatch-bound runs, follow the same selected
procedure for both executor types and supply `--dispatch-ref` at start and
`--return-ref` at finalization. Follow the [host evidence procedure](invocation.md#select-semantic-executors)
for the records and order of operations.

### Assign one complete artifact

The active submission keys are `product_contract` and `verification_report`.
Start captures mandatory original, upstream and candidate inputs. Repeat
`--input-ref` for additional local files actually supplied. Mandatory inputs
apply even when no additional input is needed.

~~~powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json role-boundary start --run-dir <run-dir> --role <role> --invocation-ref <unique-invocation-ref> --artifact <artifact-key> --input-ref <additional-local-input-path>
~~~

Retain baseline_sha256, derived artifact version, round_number, exact inputs and
submission_path from data. Omit --input-ref if there is no additional input.
Give the role that assignment, its named skill/adapter and original sources.
It completes the semantic artifact only at the returned submission_path:

| Key | Assigned run-relative file |
| --- | --- |
| product_contract | 30_execution/sub/<audit-id>/contract.yaml |
| verification_report | 30_execution/sub/<audit-id>/report.md |

The Verifier additionally uses only its assigned
40_verification/probes/<audit-id>/ directory. Other artifact roles have no probe
allowance. Canonical metadata retains the existing active path; do not substitute
the submission path. No sibling, descendant, alias, canonical/state or prior
output is writable.

### Register actual bytes and consume the registered artifact

Require a compact response with actual path, artifact ID/version, SHA-256,
invocation, status, inputs read, unresolved items and evidence references. Root
reads the file, checks the returned identity and finalizes those same bytes:

~~~powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json finalize-semantic-return --run-dir <run-dir> --artifact <artifact-key> --role <role> --invocation-ref <same-invocation-ref> --baseline-sha256 <start-result-baseline-sha256> --source <exact-start-result-submission-path> --expected-source-sha256 <actual-role-submission-sha256>
~~~

Require ok true, retain the receipt/canonical identity and run validate-run.
Root and downstream roles read the actual registered contract or report
and original sources. A compact return or receipt is not semantic readiness.
Preserve BLOCKED/NOT_READY/UNVERIFIED; do not routinely repeat specialist
adjudication or transcribe/rewrite the body. Selected persist-artifact rejects.

Changed inputs require finishing/accounting for the old invocation and issuing a
new assignment. Corrected producer bytes require a fresh invocation. After reply
loss or interrupted finalization, reissue the same matching request for
journal/receipt recovery. PREPARED blocks unrelated writers. Historical replay
may return is_current false; never reactivate old bytes, strip control markers
or recover with an incompatible old writer.

## Run Initialization and Migration

### Intake authority

At intake, apply [Root's role and responsibilities](../../../../tools/intent-tool-pipeline/docs/governance/Root_Autonomy_Instruction_v0.3.md#역할과-책임),
the [delegated decision boundary](../../../../tools/intent-tool-pipeline/docs/governance/Root_Autonomy_Instruction_v0.3.md#자율-결정의-경계),
and [intake source and delegation checks](../../../../tools/intent-tool-pipeline/docs/governance/Root_Delegation_and_Delta_Procedure_v0.3.md#1-접수에서-의도와-위임-범위를-확인한다).
Use the [delegation template fields](../../../../tools/intent-tool-pipeline/docs/governance/Task_Delegation_Contract_Template_v0.3.md#1-근거와-적용-범위)
that apply to source, scope, preserved outcomes, delegated choices, reserved
decisions and unresolved items. A simple case can record these directly in
the existing request fields. Check that the current request and supplied
materials preserve the original intent and explicit decisions. If they differ,
apply the [authority and delta checks](#authority-and-delta-checks) to the
affected scope. Root and Contractor resolve gaps within existing authority.
If the intended outcome is unclear, discuss that outcome before initialization.

### Select a request mode

For a new product, set `project.request_kind: NEW_PRODUCT` and omit
`revision_of` and `delta_request`. For a bounded revision, apply the exact
baseline checks below. For either mode, preserve older handoffs and cite useful
material through an existing permitted `source_context.authority` value.
`SUPERSEDED_CONTEXT` is not an authority enum. Use it only as a prose migration
label for superseded material.

### Exact-baseline revision

Set `project.request_kind: REVISION`. Supply `revision_of` with `run_id`,
`archive_sha256`, `product_contract_ref`, `product_contract_sha256`,
`verification_report_ref` and `verification_report_sha256`. Supply
`delta_request` with `scope_classification: BOUNDED`, at least one
`requested_changes` item, `explicit_non_changes` and `feedback_evidence`.

Require a completed release for the same target with verification and release
gates passed, report `READY` and all applicable requirements `PASS`. The
active contract, report, manifest, inspection and archive must match the complete
captured candidate binding from verification PASS. An incomplete, ineligible or
drifted baseline returns `FRESH_REQUIRED` and creates no run. A fresh build
requires a new request. A revision still needs a [complete current delta
contract](contract-adapter.md#exact-bounded-revision-control) and verification of
all applicable requirements.

### Carry forward unverified local deltas

Before normalizing the revision request, check the authoritative product history
after the exact release baseline for
`Disposition: PRE_EXISTING_DELTA_NOT_VERIFIED_BASELINE`. Compare the exact
baseline archive with current source. Include the cumulative changes in the
request's feedback, the impact map and the complete current contract. Treat a
requirement affected by an existing local delta as impacted even if the latest
request asks to preserve the locally implemented behavior. Test, package,
inspect and independently verify the combined candidate.

Collect each `Local delivery record:` history link and follow the
[local-delivery intake steps](../../minor-tool-revision/references/local-delivery.md#history-and-future-governed-intake).
Validate the records, supply exact-byte snapshots for externally located records
and bind their hashes in `source_context`. Carry forward behavior, package scope
and limitations. Only an eligible governed release can supply the baseline.

## Stage Command Map

### Initialize and validate intake

Apply [one request mode](#select-a-request-mode) first. New runs default to
control `1.2`. Set `--control-revision 1.0` or `--control-revision 1.1`
explicitly for a new run on that control. Check [executor eligibility and
capacity](invocation.md#select-semantic-executors) before initializing. To bind
host dispatch for a new control `1.2` run, add
`--dispatch-root-id <host-root-id>` as in the
[host evidence procedure](invocation.md#opt-in-and-retain-host-dispatch-evidence).
Initialize a new run directory. Resume validated existing runs in place.
Require `ok: true`. For a revision, require a resolved
`control.revision_baseline`; on `FRESH_REQUIRED`, confirm that no directory
was created.

```powershell
..\..\.venv\Scripts\python.exe ..\..\.agents\skills\build-tool-pipeline\scripts\initialize_run.py `
  --request <build-request-path> `
  --format json

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json validate-run `
  --run-dir <run-dir>
```

### Pass intake and enter contract

New requests use `handoff.next_stage: contract` for both direct intent and
supplied handoffs. Bind a supplied handoff with its local path/hash in
`source_context`. The initializer binds the request's exact bytes in
`active_artifacts.build_request.content_sha256`.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage intake --stage-status PASSED --gate-status PASSED `
  --evidence-ref build-request@<version> `
  --rationale "The request and its source context support Root and Contractor intake." `
  --next-action "Start product-contract authoring."

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage contract --stage-status IN_PROGRESS --gate-status IN_PROGRESS `
  --rationale "Root and Contractor review the original intent and delegated boundaries." `
  --next-action "Return the complete current product contract."
```

Contractor cites the exact `build-request` version/hash in contract
`source_artifacts`. Supply this identity and the actual original inputs before
invoking Contractor.

### Pass contract and enter repository analysis

Audit and activate the complete current contract with
`finalize-semantic-return --artifact product_contract --role product_contract_agent`.
Require structural validation, current consumed inputs and Contractor readiness
`PASS` or `PASS_WITH_ASSUMPTIONS`. Carry recorded assumptions into the brief.
For a revision, require the complete current contract with coverage-valid
`revision_control`. Check the [authority and delta basis](#authority-and-delta-checks)
before advancing.

Reject any acceptance method that needs the current verifier report or a future
final release-gate decision as an input to that same judgment. For example, a
requirement can check the inspected archive and confirm release is pending.
The release decision follows verification.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json validate-contract `
  --contract <run-dir>/20_contract/product_contract.yaml

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json validate-run `
  --run-dir <run-dir>

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> `
  --to-stage contract `
  --stage-status PASSED `
  --gate-status PASSED `
  --evidence-ref product-contract@<version> `
  --evidence-ref product_contract_agent:<invocation-ref> `
  --evidence-ref contract-validation:<result-ref> `
  --rationale "The active contract is structurally valid and semantically ready." `
  --next-action "Inspect the target repository and define the implementation boundary."

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> `
  --to-stage repository_analysis `
  --stage-status IN_PROGRESS `
  --gate-status IN_PROGRESS `
  --rationale "Repository analysis started from the active contract." `
  --next-action "Record repository findings and implementation constraints."
```

### Pass repository analysis and enter implementation

Record analyzed paths, constraints and the chosen product boundary in the
repository analysis evidence. Retain an audited explorer's findings when used.
Pass the repository gate, then enter implementation.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage repository_analysis --stage-status PASSED --gate-status PASSED `
  --evidence-ref <repository-analysis-record> `
  --rationale "Target paths, constraints and implementation scope are recorded." `
  --next-action "Implement and test the active contract."

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage implementation --stage-status IN_PROGRESS --gate-status IN_PROGRESS `
  --rationale "Implementation starts from the registered contract and repository analysis." `
  --next-action "Record acceptance-test evidence and implement agreed behavior."
```

On dispatch-bound runs, [record each participant](invocation.md#opt-in-and-retain-host-dispatch-evidence)
before implementation, integration or repair starts.

### Run tests and pass implementation

Run the active shell-free test plan against the official product tree. Retain
separate immutable attempts for pre-change and post-change behavior. For example,
if empty input is accepted before the fix, retain an assertion that expects the
contracted diagnostic and exit code 2 and fails for that reason. Keep the same
assertion after the fix. Include a valid input case that still succeeds.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json run-tests `
  --run-dir <run-dir> `
  --plan <test-plan-path> `
  --attempt-id <unique-test-attempt-id>
```

For implementation PASS, require `ok: true` and `data.status: PASS`. Retain
`data.attempt_path` and `data.attempt_sha256`. Use a unique ID each time. The
canonical result must identify those immutable attempt bytes. Keep
`implementation` current while packaging, inspection and harness preparation
run. The implementation gate checks the passing result at implementation PASS
and when advancing into verification.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage implementation --stage-status PASSED --gate-status PASSED `
  --evidence-ref <official-product-path> --evidence-ref <run-dir>/30_execution/test_results.json `
  --rationale "The integrated product passed its active test plan." `
  --next-action "Package and inspect the candidate, then prepare verification evidence."
```

### Package and inspect the candidate

Use the fixed default release manifest and inspection paths. Require `ok: true`
and `data.inspection_status: PASS`. These files and the archive are
pre-verification candidate evidence. Keep release `PENDING`.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json package `
  --run-dir <run-dir> `
  --spec <package-spec-path> `
  --inspect
```

On failure, check which step failed. After interruption following archive creation,
reinspect with the original manifest and archive. Rebuild and reinspect when
source, the test plan, contract approval binding or package specification changes.
Packaging invalidates the prior inspection before replacing package evidence.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json inspect-package `
  --run-dir <run-dir> --manifest <run-dir>/50_release/release_manifest.json `
  --archive <candidate-archive-path>
```

### Prepare verification evidence

Run only after candidate packaging and inspection pass. Start a fresh harness
attempt after rebuilding or reinspecting a changed candidate.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json prepare-verification `
  --run-dir <run-dir> `
  --plan <exact-binding-verifier-plan> `
  --contract <run-dir>/20_contract/product_contract.yaml `
  --manifest <run-dir>/50_release/release_manifest.json `
  --inspection <run-dir>/50_release/package_inspection.json `
  --archive <candidate-archive-path> `
  --attempt-id <unique-verification-attempt-id>
```

Bind all four explicit paths and their SHA-256 values in the plan. Meet the
plan's scenario minimums and repeat every required command on one clean
extraction with isolated temporary and output roots per command. The harness
owns a short namespace under the system temporary directory. Use
`--scratch-root` only for a bounded local or test policy.

Require all of the following before opening verification:

- `ok: true`, `data.status: PASS` and `data.extraction_count: 1`.
- An immutable attempt and summary, with `data.cleanup_status: PASS`.
- No undeclared dependency or protected mutation diagnostic.
- `python_audit_status: PASS` for every recognized Python command. A missing or
  disabled audit fails the attempt.

The harness reports `independent_verifier_judgment: NOT_PERFORMED`. Its
deterministic controls operate on argv, environment, entrypoints and the
Python runtime. The Verifier supplies independent judgment.

A null current verification report is valid before the Verifier returns. The
harness still requires and protects the upstream semantic and candidate inputs.
An already active verification report remains protected on later attempts.
A malformed report reference or protected mutation stops the gate.

### Produce the report, then set verification status

After implementation, candidate packaging, package inspection, and `prepare-verification` pass, enter verification as `IN_PROGRESS`:

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> `
  --to-stage verification `
  --stage-status IN_PROGRESS `
  --gate-status IN_PROGRESS `
  --rationale "Independent verification started against the inspected candidate." `
  --next-action "Produce and register verification_report.md."
```

Select an eligible Verifier through the [dispatch procedure](invocation.md#select-semantic-executors)
and start the `independent_verifier` boundary. Supply the original governed
inputs, registered contract, source identity, archive hash, release manifest,
package inspection, immutable harness attempt and cleanup evidence, tests,
documentation and repair history. Legacy verification permits focused probes
under `40_verification/probes/**`. Selected verification permits them only in
its assigned `40_verification/probes/<audit-id>/` directory. All applicable
requirements still need judgment. Finalize the complete report with
`finalize-semantic-return --artifact verification_report --role independent_verifier`,
using the assigned submission and expected digest on selected runs. Include the
matching `--return-ref` on dispatch-bound runs. Confirm admission and run
`validate-run` while verification remains `IN_PROGRESS`. If no eligible
Verifier is available, record why verification is pending and leave release
gated.

After validation, record the registered verifier verdict with the following command.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> `
  --to-stage verification --from-verifier `
  --evidence-ref <active-report-ref> `
  --rationale "<basis from registered report>" `
  --next-action "<follow-up based on verdict>"
```

The control plane derives both stage and gate status from the active report: for `READY` with every applicable requirement `PASS`, mark verification `PASSED`; for `NOT_READY`, mark verification `FAILED`; for `UNVERIFIED`, mark verification `BLOCKED` and acquire evidence without consuming a repair attempt unless implementation or contract changes become necessary.

Verification `IN_PROGRESS` may await report registration. Never create a terminal verification `PASSED`, `FAILED`, or `BLOCKED` state while `active_artifacts.verification_report` is null or points to a missing file.

## Selected four-round modification and threshold review

Apply only to selected "1.1" or "1.2" runs; legacy control "1.0" retains the
following Failure Routing section. All current test, candidate, readiness,
independent-verification and completed-release gates still apply.

### Reserve before modification; complete after the fresh verdict

Initial terminal verification records latest_verification_result with count zero.
Reserve before subsequent subject modification through existing update-state,
with the exact latest report and attributable modification-event IDs:

~~~powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state --run-dir <run-dir> --to-stage repair --stage-status IN_PROGRESS --gate-status IN_PROGRESS --failure-ref verification-report@<latest-version> --evidence-ref <BB-ID> --rationale "Reserve one round before subject changes." --next-action "Apply the grouped changes within this round."
~~~

Repeat --evidence-ref for several event IDs. repair.active_attempt counts rounds
started; rounds records source, requests, IN_PROGRESS and eventual result.
Initial iteration/verification, status updates and attributable evidence-only
recovery add no round. Group related defects, contract-plus-code changes,
earlier-stage visits and resumed work within the reserved round. This includes
prior PASS or incomplete-release changes; completed release stays immutable.

Resolve each bound modification event with an allowed `INPUT_CHANGED`,
`IMPLEMENTATION_CHANGED` or `DECISION_CHANGED` retry. Run affected tests,
rebuild and reinspect the candidate, and prepare fresh harness evidence. Pass
repair with the current evidence references, then follow the
[verification sequence](#produce-the-report-then-set-verification-status).
The fresh round-bound terminal report completes the ledger entry without
another count. Only a fresh PASS can proceed to release reconciliation.

Exact replay recovers the recorded start or result. Conflicting replays reject.
Preserve the count, ceiling and ledger for the life of the run.

### Recover evidence with the subject unchanged

Use this path for evidence recovery on `1.1` or `1.2` following a terminal
verdict before completed release. Require known unchanged contract/archive/source
identity. Unknown identity, drift and two null values are not equality.
Create an `EVIDENCE_GAP` event naming the exact latest report and matching
Verifier invocation. Include the report in `affected_refs` and verification
in `affected_stages`. Resolve with `EVIDENCE_ADDED`, changed evidence references
and an allowed retry with `EVIDENCE_CHANGED`.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage verification --stage-status IN_PROGRESS --gate-status IN_PROGRESS `
  --failure-ref verification-report@<latest-version> --evidence-ref <BB-ID> `
  --rationale "New evidence supports reassessment of the unchanged candidate." `
  --next-action "Obtain and register a fresh independent verification report."
```

Bind refreshed evidence to a fresh Verifier assignment. A later null-round
report may become the threshold basis only through authenticated pre-invocation
state and a finite decreasing report-version lineage back to the exhausted
completed result. Preserve that result and review the exact latest report under
the [threshold recovery proof](../../../../tools/intent-tool-pipeline/docs/contracts/round-recovery-clarification.md#required-proof).

### Stop at exhaustion and review the process

The initial allowance is four. An in-progress fourth round may finish; a fourth
PASS may advance through ordinary release gates. Further modification stops
before reserving round five. Investigate repeated root causes/non-progress early;
do not disguise subject changes as environment/evidence operations.

At exhaustion with no IN_PROGRESS round, use update-bounce-back create for
REPAIR_LIMIT_EXHAUSTED. Its origin identifies the exact latest independent_verifier
role, invocation_ref, result_artifact_ref and terminal result. Root supplies
retained round, candidate/report and original-intent references; the command
derives round_review_basis rather than accepting caller-chosen counters.

Invoke `independent_verifier` separately as an independent process reviewer
using the [threshold review adapter](verification-adapter.md#selected-threshold-process-review). For dispatch-bound
runs, add `--dispatch-ref` at start and `--return-ref` at finish.

~~~powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json role-boundary start --run-dir <run-dir> --role independent_verifier --invocation-ref <unique-process-review-invocation> --review-event <threshold-BB-ID> --input-ref <additional-retained-review-input>
~~~

--review-event is mutually exclusive with --artifact. Supply the exact returned
review_path, basis and input identities. The only durable output is
40_verification/probes/<audit-id>/round-review.json. Its precreated parent is not
a probe/ephemeral grant. There is no product-report assignment/version/receipt.
The reviewer returns actual path/hash, recommendation, allowance, unresolved
items and references; it cannot implement or authorize its recommendation.

Finish this audit directly, rather than finalizing a semantic report:

~~~powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json role-boundary finish --run-dir <run-dir> --role independent_verifier --invocation-ref <same-process-review-invocation> --baseline-sha256 <process-review-start-baseline-sha256>
~~~

Retain matching PASS before submitting a bounded recommendation for user
decision. STOP, defer or denial grants no additional allowance.

### Obtain and retain the actual user decision

Only BOUNDED_CONTINUATION with intent_impact UNCHANGED supports continuation.
The user approves the exact positive finite additional_rounds and proposed
changed approach. Preserve the actual response: silence, a Root paraphrase,
the recommendation or general approval of framework work is not approval.
An intent change requires its existing separate user decision.

Approval JSON contains schema_version "1.0",
artifact_type "iteration-continuation-approval", run_id, user_role "user", actual
response, decision "APPROVE", timezone-aware timestamp, review_path, review_sha256,
exact basis, additional_rounds, proposed_changed_approach and intent_impact
"UNCHANGED". Its timestamp follows completed review and precedes resolution.

The existing update-bounce-back resolve payload uses resolution_type USER_DECIDED,
resolved_by user and retry.allowed true with change_basis [DECISION_CHANGED].
Add continuation: review_path, review_sha256, review_invocation_ref,
boundary_evidence_ref, approval_path, approval_sha256, additional_rounds and
new_maximum_attempts. Cite approval_path in decision_refs and exact review/boundary
paths in evidence_refs. Supply the complete payload to the existing command:

~~~powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-bounce-back --run-dir <run-dir> --action resolve --payload <complete-threshold-resolution-json>
~~~

The command validates reviewer/audit/user evidence and exact current basis/subject,
then atomically resolves and adds the approved allowance. Missing, stale or
malformed authorization rejects. Exact duplicate resolution returns the original
outcome without another increment; conflicting resolution rejects. Preserve all
rounds and approvals. Every later exhaustion needs a new review and exact user
decision. No allowance waives requirement coverage, tests, candidate or release gates.

## Failure Routing

Use this section for legacy `1.0` only. Controls `1.1` and `1.2` use
[round reservation](#reserve-before-modification-complete-after-the-fresh-verdict)
or [evidence-only recovery](#recover-evidence-with-the-subject-unchanged).

### Reassess a prior PASS before completed release

If new evidence or intent challenges a passed verdict, first preserve its report
and candidate identity in the event's referenced evidence. Create an OPEN
bounce-back using `update-bounce-back` with the exact `verification-report@<version>`
in `affected_refs`, verification in `affected_stages`, and retry role
`independent_verifier` / `prior_invocation_ref` matching that report. The existing
origin fields are `role`, `invocation_ref`, `result_artifact_ref`, `result`.
Classify the actual issue; do not invent a new event enum.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage verification `
  --stage-status IN_PROGRESS --gate-status IN_PROGRESS `
  --failure-ref verification-report@<version> --evidence-ref <new-basis-ref> `
  --rationale "Recorded new basis requires independent reassessment." `
  --next-action "Obtain a fresh verifier judgment before any affected completion."
```

This works from verification PASSED or release IN_PROGRESS only when the previous
candidate binding exists; completed release cannot reopen. Release becomes PENDING.
The prior verification identity is retained as review basis and cannot authorize
release while verification is IN_PROGRESS. It also prevents candidate/contract
replacement from bypassing repair. Evidence-only reassessment resolves the event
with `resolution_type: EVIDENCE_ADDED`, `retry.change_basis: [EVIDENCE_CHANGED]`
and requires a fresh audited Verifier return. A new PASS replaces the old identity.
If code/contract changes are required, finalize the eligible NOT_READY/UNVERIFIED
verdict, mark FAILED/BLOCKED and enter repair through the existing sequence below.
That transition clears the old binding and increments the existing counter.
At two attempts, further repair remains rejected. No same-input verdict reuse.

### Repair an eligible failure

For an implementation defect or contract contradiction:

1. finalize the verifier report through `finalize-semantic-return`;
2. mark verification `FAILED` or `BLOCKED` with report evidence;
3. create an open bounce-back with retry disabled through `update-bounce-back --action create`;
4. enter repair with `--failure-ref verification-report@<version>`;
5. repair only the named defect or contradiction;
6. rerun the affected test plan with a new immutable attempt ID, regenerate and reinspect the candidate package, then run a new exact-binding verification-harness attempt;
7. resolve the event through `update-bounce-back --action resolve` with changed-artifact/evidence references and a non-empty allowed change basis;
8. pass repair and return to verification with current source and archive identities.

Entering repair must use:

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> `
  --to-stage repair `
  --stage-status IN_PROGRESS `
  --gate-status IN_PROGRESS `
  --failure-ref verification-report@<version> `
  --rationale "Verification returned an eligible evidence-backed failure." `
  --next-action "Perform bounded repair attempt <n> and rerun attributable tests."
```

Never use repair to seek a different answer from unchanged inputs. Missing candidate package evidence alone is acquired before verification and does not consume an attempt. A semantic contract revision is a contract repair and does consume an attempt even if product hashes are unchanged. Never reduce `repair.active_attempt`; the enforced maximum is `2`.

## Release Sequence

Enter release only after verification and its gate pass. Resolve blocking issues
and pending approvals that affect the gate. Apply the [cumulative delta check](#authority-and-delta-checks).
Run `validate-run`. Match the verifier's exact `candidate_binding` and the report
hash captured at verification PASS. Confirm the active source, immutable test
attempt, contract approval binding, manifest, archive, inspection and harness
hashes match that judgment. Require inspection, harness and cleanup `PASS`.
Verify the archive hash without rebuilding the archive.

Enter release with the first command when prerequisites pass. To pass release,
repeat `--evidence-ref` for the candidate binding, manifest, archive hash,
inspection, harness attempt and cleanup, verifier report and both test records.

```powershell
..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage release --stage-status IN_PROGRESS --gate-status IN_PROGRESS `
  --rationale "The passing verdict binds the current candidate and evidence." `
  --next-action "Record the reconciled release and completion report."

..\..\.venv\Scripts\python.exe pipeline_ops.py --format json update-state `
  --run-dir <run-dir> --to-stage release --stage-status PASSED --gate-status PASSED `
  --evidence-ref <candidate-binding-ref> --evidence-ref <active-report-ref> `
  --rationale "The release subject matches the independently verified candidate." `
  --next-action "Write the completion report and deliver the approved scope."
```

If a material input changed, follow the applicable repair or reassessment route
and obtain a fresh verdict before reentering release. After completed release,
use [revision intake](#exact-baseline-revision) for another governed delivery.
Separately authorized local changes use the [minor revision skill](../../minor-tool-revision/SKILL.md)
and carry forward their own evidence.

## Resume Validation

Run `validate-run` before invoking an agent or changing state. For `REVISION`,
this re-resolves the exact baseline and checks the target, archive, active contract
and verification report, manifest, inspection, candidate binding and unchanged
requirement bundles. Stop on `FRESH_REQUIRED` or `REVISION_BASELINE_DRIFT`.
Resolve the baseline problem before continuing. Any fresh build requires a new
request.

Read-compatible legacy runs may resume through the migration-compatible
`role-boundary finish` plus `persist-artifact` path. For stale procedures or an
interrupted registration, use the
[compatible recovery procedure](../../../../tools/intent-tool-pipeline/docs/contracts/agent-rollout.md#freeze-and-side-by-side-recovery).
Recover against the recorded run, then obtain fresh affected assignments before
forward use.
