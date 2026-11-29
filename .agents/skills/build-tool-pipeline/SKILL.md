---
name: build-tool-pipeline
description: Deliver an approved local software tool through Workflow B. Root and Contractor start from the request and any supplied handoff, then proceed through contract-led tests, implementation, independent verification, bounded repair, and release. Use for new or revised tools under codex_workspace/ needing staged delivery. Exclude framework maintenance, simple isolated fixes, generic analysis, and standalone documentation editing without a verified release request.
---

# Build Tool Pipeline

## Repository integration

For pipeline work, first read [the tool rules](../../../tools/intent-tool-pipeline/AGENTS.md).
The pipeline project root is `tools/intent-tool-pipeline/`, not the Nexus_AI root.
Paths such as `docs/`, `codex_workspace/`, `workspace/`, `intent_deliver/`,
`test_workspace/` and `deliverables/` in this workflow are relative to that tool root.
Shared `.agents/` and `.codex/` paths are relative to the Nexus_AI root.
Run workflow command examples from the tool directory; use the root virtual environment.
General research and standalone role use stay outside governed delivery.


Turn one approved build request into a verified local deliverable while preserving user authority, semantic-agent independence, deterministic gates, and a resumable evidence trail.

## Establish Control

1. Read the nearest `AGENTS.md` files and preserve unrelated work.
2. Read [gate-map.md](references/gate-map.md) before the first run-state change.
   Read the repository-relative `docs/governance/Root_Autonomy_Instruction_v0.3.md`,
   `docs/governance/Root_Delegation_and_Delta_Procedure_v0.3.md`, and
   `docs/governance/Task_Delegation_Contract_Template_v0.3.md` at intake and resume. They define
   decision authority and handoff content; this skill maps them to runtime gates.
3. Confirm that the request identifies a concrete tool or code deliverable. If it does not, return to ordinary repository handling.
4. Keep Root Codex in charge of run state, changes applied to the official product tree, and release.
5. Give each owned artifact one active writer. Workers prepare implementation changes in isolated workspaces.
6. A nonzero control-plane result stops the affected gate. A planned RED test attempt records the expected missing behavior while implementation remains in progress.
7. Follow [invocation.md](references/invocation.md) for Contractor, Verifier and read-only explorer work. Name the applicable skill and adapter, supply current inputs, and start the audit with `role-boundary start`. Use `finalize-semantic-return` to audit and register owner-authored semantic artifacts in one transaction. Complete an explorer or threshold process review with `role-boundary finish`. A boundary violation blocks artifact activation and advancement.
8. Keep top-level delegation Root-owned. Root may spawn bounded agents for independent work. Semantic role assignments prohibit further delegation for every executor. Built-in workers and explorers retain the execution environment's current delegation authority.

### Selected runs and legacy behavior

Control `1.2` runs, including new runs initialized without a selector, use the workflow-owned registry and
[assignment entry](references/assignment-entry.md). The child loads mandatory
procedures through its exact assignment; Root supplies intent and assignment
identity instead of assembling a substitute procedure list. Selected `1.1`
file/round rules below also apply, with mandatory result binding and current
procedure checks described by the invocation reference. Revision
`ITP-20261101-DEFAULT12` (2026-11-01), authorized by the user after S7,
makes this the new-run default; existing run behavior remains unchanged.

The current new-run default is control.semantic_role_boundary: "1.2".
The "1.1" procedure below remains supported and also supplies `1.2` transport
and round rules. New legacy runs require explicit `--control-revision 1.0`;
`--control-revision 1.1` remains an explicit compatible route. Do not silently
upgrade existing runs or infer their selection from semantic-role choice. Follow the
[rollout procedure](../../../tools/intent-tool-pipeline/docs/contracts/agent-rollout.md)
for compatible recovery and procedure-drift handling. Read
[invocation.md](references/invocation.md) for the transport branches.
Generic roles and generic contract/verifier skills remain reusable independently
of this pipeline; only an explicit governed call loads these procedures.

| Control | Owner-authored semantic output | Modification bound |
| --- | --- | --- |
| Legacy "1.0" / supported historical control | Complete body returned; Root saves and finalizes unchanged | Existing two-attempt policy |
| Selected "1.1" / "1.2" | Complete file at start-result submission_path; compact actual identity/status return; Root registers exact digest; "1.2" also binds original procedures | Four lifetime rounds initially, with finite continuation only after independent review and explicit user approval |

Root reads actual registered artifacts and ensures that downstream consumers do
the same. A compact return, file existence or registration receipt is not a
semantic readiness verdict. Coordinate source/authority and deterministic checks
without routinely duplicating specialist adjudication or transcribing bodies.

### Budget and reuse agent threads

Treat spawned agents as task-scoped, reusable threads. A completed turn does not
prove that the runtime released the agent or its thread slot, and Root must not
assume that it did.

- Before initializing a run and before every spawn, check the host's callable
  types, live agent inventory, and available capacity. Account for retained
  threads even when their most recent turn is complete.
- Select Contractor and Verifier executors individually using the
  [dispatch procedure](references/invocation.md#select-workflow-b-executors).
  Check effective instructions and assigned-file permissions. Refresh a stale
  custom role's context before relying on that registration.
- Reserve slots for required roles before assigning optional workers or explorers.
  Contractor and Verifier may run sequentially in distinct instances. Plan before
  initializing a run that needs both. If an existing run cannot obtain an eligible
  Verifier, record the reason and leave verification and release gated.
- Reuse a compatible retained agent for its governed role through
  `followup_task` when the host supports it and that instance remains eligible.
  Send the new invocation, current inputs and binding. Record the reason and
  capacity impact when a fresh instance is needed. Keep each fixed custom type
  on its registered role and each reused generic instance on its assigned role.
- For Workflow B, exclude Root, Contractor, and any implementer, integrator or
  repairer from the Verifier instance. A new prompt or invocation reference does
  not change an instance's identity or history.
- Confirm the selected agent or a new slot before starting the role boundary.
  If dispatch fails after a baseline and protected bytes subsequently change,
  use a new invocation and baseline on resume.

Accept the user's best available intent, including UX-only input. Root and
Contractor resolve missing conditions during intake and contract authoring with
bounded evidence gathering. The user supplies the intended outcome and any
material decisions reserved to them. Keep open-ended research and new objectives
outside this delivery pipeline. When a decision blocks progress, return the
specific question and the evidence gathered so far. Reserve repair attempts for
eligible failures.

## Optional documentation work
Before candidate packaging, assess the product documentation using
[optional workflows](../intent-tool-pipeline/references/optional-workflows.md).
Required documentation defects remain implementation obligations. Suggest
optional restructuring; execute only within existing user authorization.
An explicit request for a new verified release of a documentation revision
belongs to B, even if the product's executable behavior is unchanged.
Keep all existing contract, test, candidate and verification gates.
Documentation-only editing without release uses the rework skill.

## Create the Run

Start new governed delivery in Workflow B with Root and Contractor. Set
`handoff.next_stage: contract` on every new request. If the user supplies
a handoff, retain it and its available original sources as authorized
`source_context` inputs. Contractor checks those inputs against the intended
outcome and existing delegation. Record the intake rationale and leave the
compatibility framing stage and gate `PENDING` with no active frame.

Workflow A is retired. Preserve historical A runs and their evidence. An existing
run that already passed framing with an audited current brief may enter B at
contract when delivery is authorized. Validate the request, original sources
and brief, and preserve the recorded owner, byte identity and route. An incomplete
A run stays read-only. If delivery is separately authorized, its useful material
can enter a new B request as source context.

Normalize the user request into an active artifact-contract `1.0` `build_request.yaml`. Preserve the user's words through source references, distinguish approved decisions from assumptions, and expose blockers. Choose exactly one initialization mode:

- `NEW_PRODUCT`: set `project.request_kind` to `NEW_PRODUCT` and omit `revision_of` and `delta_request`.
- Exact-baseline `REVISION`: set `project.request_kind` to `REVISION`; provide `revision_of` with `run_id`, `archive_sha256`, `product_contract_ref`, `product_contract_sha256`, `verification_report_ref`, and `verification_report_sha256`; and provide `delta_request` with `scope_classification: BOUNDED`, at least one `requested_changes` item, `explicit_non_changes`, and `feedback_evidence`.

For `REVISION`, the initializer resolves the named completed run, same target repository, `READY` all-requirement PASS report, active contract/report bytes, passing release and verification gates, and the captured contract/manifest/inspection/archive candidate binding. Any missing, ambiguous, broad, incompatible, stale, or hash-mismatched baseline returns `FRESH_REQUIRED` and creates no revision run. Never silently convert it to a fresh build.

Before normalizing a revision request, inspect the target product's authoritative revision history for entries after the exact baseline marked `Disposition: PRE_EXISTING_DELTA_NOT_VERIFIED_BASELINE`. Compare the exact baseline archive with the current product tree, preserve every such entry as source/feedback evidence, and include its behavior in the cumulative delta request and complete current contract. Treat affected baseline requirements as impacted even when the new request asks only to preserve the already implemented behavior. These entries are never eligible baselines by themselves; the current candidate must pass applicable tests, packaging, inspection, and independent verification as one combined revision. If the exact baseline is ineligible, follow `FRESH_REQUIRED` without promoting a minor revision or refreshing hashes.

Collect each history link written as `Local delivery record: ` followed by a backtick-enclosed repository-relative manifest JSON path. Follow the minor skill's [local-delivery intake procedure](../minor-tool-revision/references/local-delivery.md) to validate those records and retain their exact hashes in the existing hash-bound `source_context` before initialization. For external authoritative source, supply exact-byte record snapshots inside the pipeline project using existing permitted context fields; this enables discovery without changing B target or baseline eligibility. The initializer checks discovered records and retains a receipt without changing the request schema. Carry source behavior, package scope, and limitations into cumulative delta evidence; package records never establish a verified baseline. A known coherent local patch base may exist while the formal pipeline baseline is unknown. Do not bypass a failed B gate by creating a local package.

The initializer records `control.revision_baseline` only for an eligible
revision. The `framing` stage and `problem_frame` key remain for compatibility.
Historical records retain original owners and hashes. Exact delta-baseline
eligibility still requires the fully captured verified-candidate binding.

Initialize the fixed run hierarchy with:

```powershell
..\..\.venv\Scripts\python.exe ..\..\.agents\skills\build-tool-pipeline\scripts\initialize_run.py `
  --request <repository-relative-build-request>
```

To opt into dispatch evidence for a new control `1.2` run, add
`--dispatch-root-id <host-root-id>` as described by the
[Workflow B dispatch procedure](references/invocation.md#select-workflow-b-executors).

Never reuse or overwrite an existing run directory. Resume an existing run from its active artifacts instead.

Preserve earlier handoffs and plans. Cite useful material through
`source_context` and build a complete current request and contract.
`SUPERSEDED_CONTEXT` remains a prose migration label. Use the existing
authority values and exact revision-baseline checks.

## Execute the Stages

Run the applicable stages in this order:

1. `intake`
2. `contract`
3. `repository_analysis`
4. `implementation`
5. candidate packaging and inspection
6. `verification`
7. `repair` only after an eligible verifier failure
8. `release`

At every stage:

1. Read the active upstream artifacts and `run_state.json`.
2. Perform only the current stage's work.
3. Use the selected transport from invocation.md: legacy Root saves the complete returned body; selected "1.1" uses the specialist's exact assigned file and actual digest. Root calls finalize-semantic-return with the start baseline and selected --expected-source-sha256. The command audits, validates, archives, registers and activates recoverably. Never transcribe selected bodies, manually activate them or treat registration as readiness.
4. Record active artifact versions, decisions, blockers, approvals, invocation references, and bounce-back events before retrying or redirecting work. Create and resolve bounce-backs only through `update-bounce-back`; never edit their run-state array directly.
5. Validate the run and execute the mapped deterministic command.
6. Advance only after the stage and gate are both `PASSED`.

### Intake

Have Root own and persist `00_intake/build_request.yaml`. Preserve the user's
original request/source references, outcome, target, constraints and delegated
decisions. Root and Contractor identify unresolved conditions against the
original intent and any supplied handoff. A fundamentally unclear outcome needs
focused discussion before starting governed delivery.

### Root coordination and critical review

Root normalizes intent, resolves outstanding specialist questions using the
original intent, prior decisions and implementation context, and obtains bounded
technical evidence or makes choices within existing delegated authority. Use an
explorer only for a concrete independent repository question
when it fits the retained-agent budget; otherwise Root reads the code directly.
Never run protected-tree writes during a read-only boundary audit.

Contractor authors the contract and the Verifier owns independent judgment.
Root owns implementation and integration. If a required role has no eligible
executor, preserve the run and its blocker.

Contractor corrects contract omissions when evidence settles them. For an
outstanding issue, Contractor gives Root the sources checked, precise question,
practical differences between plausible
answers, and a recommendation when supported. Root brings a material user-reserved
choice to the user after checking existing evidence and authority. The specialist
incorporates the answer and reevaluates readiness. Record the sources, question,
consequences, answer, decision authority, changed basis and next owner using the
existing bounce-back summary and references and the affected artifact.
If a repeated question has no changed basis, stop the unchanged retry and isolate
the actual decision. Do not invent an additional automatic repair allowance.

### Contract

At intake, compare the original source intent, delegation and cumulative changes
against the request and any supplied handoff. Contractor corrects obligations
when the sources settle them and sends outstanding questions to Root. Root
resolves gaps within existing authority and brings material user-reserved
choices to the user. Implementation discrepancies enter bounded repair after
an eligible Verifier failure.

Assign the `product_contract_agent` role to the selected Contractor executor.
Name [contract-adapter.md](references/contract-adapter.md) and require the
author-product-contract procedure and one complete artifact-contract 1.0 contract.
Legacy calls return the full body. Selected `1.1` and `1.2` calls write only the
assigned submission and return its identity and status. Audit and register the
unchanged contract using `finalize-semantic-return`, then run `validate-contract`.

Supply original authorized intent sources, delegated decisions, the request
and any supplied handoff. Cite the exact `build-request` version and hash in
contract `source_artifacts`. Only a continuing historical run with completed
framing cites its active `problem-frame` version and hash. Bind local intent,
delegation and supplied handoff snapshots by path and SHA-256 in the request's
`source_context`. Root checks consumed-input currency at adoption and
advancement. Contractor evaluates supplied proposals independently against source
intent, proposed defaults, failure modes and practical constraints.

Contractor designs the behavioral acceptance criteria in the contract. Write
observable, source-linked `REQ-###` requirements and link each to its `ACC-###`
checks. Define inputs, expected outputs or state changes, and how to check them.
Cover a representative success case, consequential boundaries or failure paths,
and a falsifying case that would expose a plausible wrong implementation. For
example, when an empty file must be rejected, specify both a valid file that
produces the expected result and an empty file that emits the exact diagnostic
and exits with code 2. Use executable checks where the behavior can be measured,
and name the applicable inspection, analysis or demonstration for other
obligations. Tie cases to actual requirements and risks.

For a `REVISION`, require the full current contract plus `revision_control.mode: DELTA`, the exact `revision_control.baseline`, hash-bound `unchanged_requirements`, and an `impact_map` that covers every requested change and explicit non-change exactly once. Each map entry records its disposition, baseline/current requirement references, source/test/documentation/packaging references, migration impact, and `ALL_APPLICABLE_REQUIREMENTS` reverification scope. Classify every baseline and current requirement exactly once as unchanged or impacted, keep those sets disjoint, and treat a changed shared acceptance record as impacting every linked requirement. A delta contract still requires verification of all applicable requirements.

When revising any active semantic artifact, use `finalize-semantic-return` rather than an ad hoc archive/swap. It copies the active bytes to history, verifies a same-directory temporary payload, atomically replaces the canonical path, activates the validated identity, and restores exact prior bytes on failure. `role-boundary finish` followed by `persist-artifact` remains available only for migration-compatible older orchestration. Never leave `run_state.json` pointing at a missing artifact during an archive/swap.

Implementation starts only when contract readiness is `PASS` or
`PASS_WITH_ASSUMPTIONS` and the carried assumptions are visible. Root passes the
registered contract, relevant REQ and ACC IDs, agreed interfaces, scope and
expected evidence in the implementation brief. Each worker receives its
acceptance cases and exclusive file ownership.

Reject a self-referential acceptance sequence. An applicable requirement judged before release may require the inspected candidate package and may require proof that release is still pending, but it must not require the verifier's already-completed report or Root's future final release-gate decision as input to that same verification. Keep final release authorization as a Root orchestration invariant evaluated after `READY`.

### Repository Analysis

Use a read-only explorer for focused codebase questions when the target already exists or repository conventions affect implementation. Apply the no-write role-boundary audit and have Root record the analyzed paths, constraints, selected implementation boundary, and evidence reference.

Do not turn repository analysis into a second product-framing or contract-authoring stage.

### Implementation

Root implements the active contract, owns architecture decisions affecting multiple
components, and integrates accepted changes into the official product tree. Add or
update tests and user documentation, preserve the deliverable's revision history,
and use the repository virtual environment.

Before writing source, identify the implementation's main responsibilities and choose cohesive module boundaries. Separate domain computation from configuration or input validation, orchestration, rendering, and persistence or publication when they can change independently. If one module would combine three or more such concerns, split it or record why a cohesive single-module design is preferable. Keep a thin stable facade when useful, retain a small cohesive script when separation would add only indirection, and never split solely to meet a line-count target. Treat this as an implementation-quality check, not a product-contract requirement unless observable behavior, feasibility, compatibility, risk, or acceptance depends on the boundary.

Record reversible implementation choices as `AGENT_DECIDED` only when they preserve observable behavior, scope, compatibility, and acceptance. Escalate material choices instead.

After contract readiness and before editing product files, assess what can proceed
independently using the [delegation policy](../../delegation-policy.md).
For each worthwhile assignment, agree the interface, give the worker exclusive
file ownership and an isolated workspace, and define one observable integration
result. If the live inventory leaves capacity after reserving required roles,
dispatch the worker and proceed with Root's complementary task. Root integrates
and tests the combined work. Record a material reason for direct work or the split
in the existing implementation notes. The Verifier judges the integrated candidate
from a separate context.

For new or changed executable behavior, use the contract's relevant acceptance
cases to write or adapt tests before changing production code. Run them against
the pre-change implementation and retain RED evidence when a test fails for
the expected behavioral reason. If a case already passes, record that result
and determine whether the behavior already exists or the test misses the
contract. For non-executable criteria, collect evidence with the named method.
Then implement the change and rerun the same behavioral assertions for GREEN.
Keep positive, falsifying and applicable regression cases in the integrated
suite. Correct test infrastructure failures before assessing RED.

Run the active shell-free test plan on the official product tree with
`run-tests --attempt-id <unique-id>` before requesting implementation `PASSED`.
The command writes immutable evidence under
`30_execution/test_attempts/<attempt-id>/test_results.json` and updates the
canonical `30_execution/test_results.json` with the attempt identity and hash.
Use a fresh attempt ID for each run. The control plane checks recorded passing
evidence when recording implementation `PASSED` and when advancing from that pass
into verification. Keep implementation current through candidate packaging,
inspection and `prepare-verification`.

Create and inspect the contract-bound candidate archive with `package --inspect`
before invoking the verifier. Review both steps in the returned result and use
`inspect-package` for reinspection of an existing candidate. Keep the release stage `PENDING`
while the archive, manifest and passing inspection serve as candidate evidence.
Packaging invalidates prior inspection. Regenerate and reinspect the candidate
whenever attributable source, tests, package specification or contract approval
binding changes.

### Verification

After implementation, tests, candidate packaging, and package inspection pass, run `prepare-verification` against a plan bound to the exact active contract, manifest, inspection, and archive paths and SHA-256 values. Require an immutable PASS attempt, one extraction, complete fresh command repetition, PASS cleanup evidence, no undeclared-dependency or protected-mutation diagnostic, and `python_audit_status: PASS` for every recognized Python command. A missing or disabled Python audit activation is a failed attempt, not an optional evidence gap. The harness prepares deterministic evidence only: `independent_verifier_judgment` remains `NOT_PERFORMED`, and its layered argv/environment/entrypoint/Python-audit controls are not an OS sandbox.

At this pre-verifier boundary, a null current verification report is the normal state because the independent verifier has not produced its judgment yet. Require and protect the active build request, product contract, run state, source, manifest, inspection, and archive; protect any audited frame carried forward from a completed historical A run. If an already active verification report exists during a later attempt, protect its exact identity too; a malformed non-null report entry still fails closed.

After the harness passes, enter verification as `IN_PROGRESS` to open the
report-registration window. Start the `independent_verifier` role boundary for
the eligible executor identified by the [dispatch procedure](references/invocation.md#select-workflow-b-executors).
Give it original governed inputs, the registered contract, exact candidate
identities, harness attempt and cleanup evidence, test evidence, release
manifest, package inspection, documentation, and repair history. Require
it to use the independent-verification workflow and explicitly named
[verification-adapter.md](references/verification-adapter.md). The Verifier
independently assesses every applicable requirement, including whether the
acceptance checks distinguish expected behavior from plausible wrong behavior.
Use passing tests and RED/GREEN evidence alongside direct candidate checks or
authorized probes where needed. The legacy probe
allowance is `40_verification/probes/**`. Selected `1.1` and `1.2` artifact calls
use only the exact assigned report file and their own
`40_verification/probes/<audit-id>/` directory. Symlink or junction escape is a
boundary violation.

Finalize the verifier-owned report through `finalize-semantic-return` to activate
its hash-bound run-state reference unchanged. After `validate-run`, record the
terminal result with `update-state --to-stage verification --from-verifier`. The
control plane maps `READY` with complete `PASS` coverage to `PASSED`, `NOT_READY`
to `FAILED`, and `UNVERIFIED` to `BLOCKED` for both the stage and gate. Root uses
the recorded result to decide what evidence to acquire or implementation to
repair. Verification PASS captures both the report identity and the exact
contract/manifest/inspection/archive candidate binding used for release
reconciliation and future revision eligibility.

### Repair

For selected "1.1" or "1.2" runs, use the four-round procedure under Enforce the Repair
Bound and the gate-map. After any terminal result, reserve an IN_PROGRESS round
before adopting subject changes, including contract-plus-code corrections,
previous PASS or incomplete-release changes. Bind --failure-ref to the exact
latest report and repeat --evidence-ref for the existing modification-event IDs.
Several issues, role calls, earlier-stage visits and resumed edits can share that
round; the fresh round-bound terminal report completes it without another count.
Do not reuse a report produced before reservation. Clear/rebuild affected release
authority through existing commands and retain immutable prior report bindings.

Evidence-only recovery consumes no round only when contract, archive and source
identity are known and unchanged. Missing identity or drift cannot establish
equality. A fresh null-round recovery report may become the threshold basis only
through authenticated EVIDENCE_GAP lineage to the exhausted completed result;
preserve that result and bind review/approval to the exact latest report.

The remaining repair text in this subsection describes legacy control "1.0":

When new intent/evidence invalidates a prior PASS before completed release, record
the current verifier reference and changed basis in an open bounce-back, then use
the gate-map's controlled verification revalidation entry. The old candidate
binding remains historical/current review context, not release permission.
Evidence-only review needs a fresh Verifier return. Code or contract changes require
an eligible FAILED/BLOCKED verdict and formal repair before adoption; revalidation
does not reset or bypass the two-attempt limit. A completed release is immutable:
subsequent governed candidate or formal release changes use revision intake.
Separately authorized bounded local changes may use `$minor-tool-revision` with
carry-forward evidence; they cannot alter this run or its released evidence.
Never edit gate statuses by hand.

Enter repair only for an evidence-backed implementation defect or contract contradiction. Follow the bounded repair policy below, rerun attributable tests, regenerate and reinspect the candidate package, resolve the bounce-back with a changed basis, and return to the verifier.

Do not enter repair merely because an expected candidate package or inspection was not supplied to the verifier. Acquire that evidence while implementation remains the current passed stage, then re-invoke verification. A contract change still requires the product-contract owner and a version increment; if such a semantic change is necessary, it is a contract repair and uses one bounded repair attempt even when product hashes remain unchanged.

### Release

Enter release only after verification is `READY`, every applicable requirement is `PASS`, default-path test evidence and the currently inspected candidate package still pass, and no blocking issue or pending approval remains.

Revalidate that the active source, test-plan attempt, contract approval binding, release manifest, archive, package inspection, harness attempt, and verification report are the exact candidate evidence the verifier judged. `update-state` and `validate-run` reconcile current bytes with the report and `candidate_binding` captured at verification PASS. Enter release, attach that evidence, and pass the release gate without rebuilding the archive after verification. Any material change makes verification stale and returns the run to tests, candidate packaging, inspection, harness preparation, and independent verification. Never package a governed candidate or formal release through an ad hoc archive command and never claim release success before inspection and verification both pass. Separately authorized local delivery follows the minor skill and repository-root `deliverables/` ownership; it confers no release-gate or exact-baseline eligibility.

## Preserve Artifact Ownership

Keep these semantic and persistence boundaries:

| Artifact | Semantic owner | Persistence owner |
| --- | --- | --- |
| `build_request.yaml` | User intent; Root normalization | Root |
| Historical `problem_frame.md` | Recorded historical owner | Retained evidence |
| `product_contract.yaml` | `product_contract_agent` | Root |
| `run_state.json` | Root and approved control-plane transitions | Root/control plane |
| `verification_report.md` | `independent_verifier` | Root |

Treat `test_results.json`, `release_manifest.json`, `package_inspection.json`, and the completion report as deterministic or reporting evidence, not new semantic coordination artifacts.

Each active `product_contract` and `verification_report` reference carries the
artifact version, canonical path, SHA-256, semantic owner, `root_codex`
persistence owner, source invocation and matching boundary PASS evidence.
Historical frame references preserve their recorded identities.

## Decide or Escalate

Resolve discoverable context and reversible implementation choices without interrupting the user. Record the decision and rationale when it affects later work.

Stop and ask the user when progress requires a material unresolved behavior, scope or UX decision outside existing intent and delegated authority, new external authority, an unsafe action, an incompatible contract change, a waiver, or acceptance of material risk. Routine choices already covered by delegation do not require another approval. Record the blocker or approval in `run_state.json`; do not rely on chat history alone.

First investigate the question with bounded evidence gathering. When the unresolved
matter requires open-ended theoretical experimentation, model exploration, or a
new product objective, preserve the resolved parts and return the exact decision
for separate discussion. Missing technical guidance alone is not a blocker.

Use the execution environment's current delegation authority for internal custom-agent calls. If an invocation would transmit artifacts outside the currently authorized boundary, obtain artifact-specific approval and record it before transmission.

## Enforce the Repair Bound

Legacy control retains at most two automatic repair attempts. Selected "1.1"
starts with repair.maximum_attempts: 4 and repair.active_attempt: 0; active_attempt
counts rounds started and its existing rounds ledger substantiates the count.
Use update-state to reserve before modification; never edit the count, ceiling
or ledger by hand, reset them on resume or create a replacement run to obtain
free allowance for the same unfinished work.

Before retrying verification:

- resolve the originating bounce-back through `update-bounce-back`;
- record changed artifacts or evidence;
- set at least one allowed change basis;
- rerun the affected tests;
- regenerate and reinspect the candidate archive;
- update source and archive identity;
- request focused revalidation plus any dependency scope named by the verifier.

If the same root cause repeats, investigate non-progress or a contract/architecture
problem early; do not consume remaining allowance on unchanged patches. Legacy
control stops after its second unsuccessful attempt with REPAIR_LIMIT_EXHAUSTED
and escalation.

For selected "1.1", the fourth in-progress round may finish and a fourth PASS
may advance through ordinary quality/release gates. Before any later modification
at exhaustion, create REPAIR_LIMIT_EXHAUSTED through update-bounce-back. Obtain a
separate independent_verifier process review using --review-event, finish its
exact-file audit and retain PASS, then present a bounded recommendation and its
changed approach for explicit user approval. Root cannot approve or paraphrase
the user's response into authority. Resolve only the specific finite allowance
and unchanged-intent approach through USER_DECIDED by user, with retained review
and actual response evidence. The command atomically adds that allowance; replay
does not add it again. Denial, defer or STOP leaves the ceiling unchanged. Repeat
review and approval at every later exhaustion; no quality gate is waived.
See the gate-map for the exact commands, evidence fields and recovery rules.

Treat missing evidence as evidence acquisition, not an implementation repair, unless code or contract changes are actually required.

## Maintain Continuity

Before pausing or yielding:

- validate the run;
- update `next_allowed_action`;
- persist active artifact versions and invocation references;
- record open blockers, `required_approvals`, and bounce-backs;
- state the exact safe resume point.

On resume, reread this skill, the active `run_state.json`, and every active artifact. Run `validate-run` before new work. For a `REVISION`, this re-resolves the exact baseline and stops on archive, contract, report, manifest, inspection, target, or requirement-bundle drift; follow `FRESH_REQUIRED` rather than weakening or silently refreshing the baseline. Reconstruct state from artifacts, never from memory or transcript alone.

## Report the Outcome

Read [completion-report.md](references/completion-report.md) before reporting delivery, escalation, or cancellation. Store the report at `50_release/completion_report.md` for a released run and include its path in the user handoff.

Do not mark framework-phase approval or product acceptance on the user's behalf. End a successful run as delivered and awaiting user approval unless explicit approval is already recorded.

## Revision History

### 2026-10-23 — MP-20261023 local delivery intake

- Trigger: approved minor-revision local patch/full packaging while retaining formal release rules.
- Difference: B consumes linked hash-bound local delivery records as cumulative delta; ad hoc packaging and subsequent-release restrictions explicitly govern B candidates/formal releases.
- Compatibility: request/artifact schemas, exact baseline eligibility, independent verification and failed-gate stops are unchanged; external source evidence does not relax B target rules.
- Verification: all three modified skill entry points passed `quick_validate.py` in Python UTF-8 mode using the repository virtual environment; `git diff --check` passed. CLI flags and record fields were compared with implemented controls; broader integration evidence belongs in the framework revision record.
- Limitation: accepted local delivery records establish no formal release or baseline eligibility.

### 2026-09-13 — TW-20260913

- Trigger: requested two-workflow transition after practical product revisions.
- Difference: A prepares a consumable handoff; B starts with Root + Contractor
  through prepared or direct intake, source-bound adoption and selective returns.
- Components: this skill, gate/report references, semantic role guidance and controls.
- Compatibility: existing artifact/stage names and two repairs remain; old unbound
  runs retain their interface. New direct intake uses existing handoff metadata.
- Completed checks and limitations: see the authoritative sequential evidence and
  final regression results in `workspace/framework_development/two_workflow_review.md`.

### 2026-09-09 — intent realization and critical contract boundary

- Trigger: user requested removal of the pipeline framing agent, stronger delegated
  realization of incomplete intent, and critical review against confirmation bias.
- Change: new runs route to `intent_realizer`; Root coordinates bounded technical
  gaps and contractor independently challenges proposals against original intent.
  Existing framing skill remains unchanged for general use.
- Components: new role/skill, control-plane per-run owner, pipeline/contract guidance,
  reports and regression tests. Historical stage/path names stay compatible.
- Verification and limitations: authoritative completed evidence is recorded in
  `workspace/framework_development/intent_realization_revision.md`.

### 2026-09-07 — persistent-agent budget and reuse policy

- Trigger: repeated Jitter Management revisions retained completed semantic
  agent threads until a later packaging run could not spawn its required
  `problem_framer` and returned `agent thread limit reached`.
- Behavioral difference: Root now preflights task-lifetime agent capacity,
  keeps one reusable agent per exact semantic role, records any justified fresh
  instance, reserves required roles before optional delegation, and never
  assumes completion releases a slot. A failed post-boundary spawn requires a
  new invocation baseline after protected state changes.
- Principal components: this skill and `references/gate-map.md`.
- Compatibility and migration: product, artifact, and run-state schemas are
  unchanged. Existing agents may be reused only for their fixed roles; existing
  runs resume from validated artifacts with a fresh boundary when required.
- Verification: `quick_validate.py` passed under Python UTF-8 mode; the
  build-pipeline skill, delegation-policy, revision-framing, and control-plane
  regression set passed 85 tests with 1 skipped; `git diff --check` passed.
- Known limitation: the current collaboration surface exposes no agent-disposal
  operation, so a new root task may still be required when an existing task has
  already exhausted its retained thread budget.

### 2026-09-04 — out-of-pipeline minor-delta intake compatibility

- Trigger: framework review identified that locally tested minor tool revisions need a durable path into a later exact-baseline pipeline run.
- Behavioral difference: revision intake now discovers marked post-baseline minor revisions, carries them as cumulative delta rather than baseline evidence, and requires their affected requirements to be included in current contract and verification scope.
- Principal components: revision intake guidance in this skill and the new `$minor-tool-revision` workflow.
- Compatibility and migration: pipeline schemas and exact-baseline eligibility rules are unchanged; existing runs remain valid, and unmarked historical changes still require ordinary repository analysis.
- Verification: the new minor-revision skill passed `quick_validate.py` under Python UTF-8 mode; 27 relevant pipeline-skill, delegation-policy, and revision-framing regression tests passed.
- Known limitation: the marker is documentation-driven; repository/archive comparison remains necessary to detect unmarked source drift.

### 2026-09-17 — SS-20260917: reusable semantic roles and explicit workflow binding

- Trigger: user-approved separation of custom-agent semantics from A/B procedures.
- Difference: role definitions retain independent judgment and common runtime
  boundaries; skills and named adapters bind repository-specific execution rules.
  Generic role use no longer requires pipeline artifacts. Governed invocations
  must still load their adapters and pass the existing gates.
- Components: four role definitions, A/B and generic role skills, invocation and
  role adapter references, repository guidance and policy regression tests.
- Compatibility: role IDs, model/effort/sandbox settings, schemas, run ownership,
  exact revision checks, repair limits and control-plane code are unchanged.
  Existing child sessions must not be assumed to reload changed instructions.
- Verification: repository .venv targeted suite 63 passed; full suite 230 passed,
  3 Windows-symlink privilege skips and one expected duplicate-ZIP fixture warning;
  all six skill validators, CLI help and integration diff checks passed. Four
  native ordinary-role trials and A/direct-B/verifier artifact finalization ran.
  Missing-procedure and blocked-frame gate checks refused unsupported progression.
- Limitations: finite synthetic trials, not a new real-product delivery or a
  universal guarantee of model behavior. Legacy/prepared/revision control coverage
  is deterministic; no new full native delivery was run for each such combination.
- Authoritative rule mapping, results and evidence: see
  `workspace/framework_development/ss_review.md`.
