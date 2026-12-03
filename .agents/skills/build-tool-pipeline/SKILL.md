---
name: build-tool-pipeline
description: Deliver an approved local tool under codex_workspace/ through contract authoring, implementation, independent verification, bounded repair, and release. Use for new or revised tools requiring governed delivery. Framework maintenance, isolated fixes, general analysis, and standalone documentation edits stay outside this procedure.
---

# Build Tool Pipeline

## Start or resume

Read applicable `AGENTS.md` files and the [tool rules](../../../tools/intent-tool-pipeline/AGENTS.md).
Preserve unrelated work. Run commands from `tools/intent-tool-pipeline/` using
the repository's `.venv`. Workflow paths are relative to the tool root. Shared
`.agents/` and `.codex/` paths are relative to the repository root.

Start a new run at intake. For an existing run, read `run_state.json`, the active
artifacts and the [resume checks](references/gate-map.md#resume-validation).
Run `validate-run` before new work. Apply the
[resume authority checks](../../../tools/intent-tool-pipeline/docs/governance/Root_Delegation_and_Delta_Procedure_v0.3.md#2-기존-실행을-재개할-때-적용-기준을-확인한다).
Preserve the recorded control revision, identities and round history.

| Stage | Evidence needed to move on |
| --- | --- |
| [Intake](#intake) | Validated request and source context |
| [Contract](#contract) | Registered, current contract with passing readiness |
| [Repository analysis](#repository-analysis-and-implementation) | Paths, constraints and implementation boundary |
| [Implementation](#repository-analysis-and-implementation) | Passing tests, inspected candidate and passing harness |
| [Verification](#verification) | Registered independent verdict covering every applicable requirement |
| [Repair or reassessment](#repair-or-reassessment) | Changed basis and fresh evidence for revalidation when needed |
| [Release](#release) | Reconciled candidate and passing release gate |

Read the active inputs and the references for the current action. Retain
decisions, evidence, invocation IDs and blockers. Run `validate-run` and the
applicable deterministic checks. A nonzero result stops the affected gate.
Record expected behavioral RED as implementation evidence.

Advance only when the stage and gate both pass, except for controlled repair
and reassessment. Use `update-state` for statuses and
[state bookkeeping](references/gate-map.md#state-bookkeeping) for request edits,
blockers and `required_approvals`.

## Own decisions and protect independence

- Root owns run state, official product source, top-level delegation and release.
  The Contractor owns contract meaning and readiness. The Verifier owns
  independent judgment. Assign one active writer per artifact and isolate worker
  changes. Semantic executors may never delegate. Built-in workers and explorers
  retain the host's delegation authority.
- Before initialization and every spawn, check callable types, retained agents
  and capacity. Reserve eligible Contractor and Verifier slots before optional
  work. Keep the Verifier distinct from Root, the Contractor and anyone who
  implemented, integrated or repaired the candidate. If a required role cannot
  run, record the blocker and preserve the run. Follow
  [executor selection](references/invocation.md#select-semantic-executors).
  Before assigning either role, read its model and effort for the active harness
  from [role-presets.json](../../../role-presets.json). Apply the preset directly.
  For a Codex fallback, pass both values explicitly with `fork_turns="none"`.
- Resolve factual gaps and delegated choices from original intent, prior
  decisions and bounded investigation. Keep open-ended research and new
  objectives outside delivery. For a material user-reserved choice, record the
  blocker and ask the user for the exact decision, with evidence and consequences.
  When intent or behavior changes, compare both the change and its cumulative
  effect with original intent and explicit decisions. Use the
  [authority and delta checks](references/gate-map.md#authority-and-delta-checks)
  and [bounce-back procedure](references/gate-map.md#record-a-bounce-back).

### Invoke a governed role

1. Follow the [role audit and reuse procedure](references/gate-map.md#semantic-invocation-boundary).
   Start with `role-boundary start`. Supply original inputs, current artifact
   identities and the named role procedure.
2. For `1.1` and `1.2`, [assign the exact file](references/gate-map.md#assign-one-complete-artifact).
   The specialist writes the complete file and returns its actual identity,
   digest and status. On `1.2`, Root also supplies the assignment identity and
   the specialist follows the [bound assignment entry](references/assignment-entry.md).
   Root confirms the [exact-file registration evidence](references/gate-map.md#register-actual-bytes-and-consume-the-registered-artifact).
   On `1.0`, follow the [legacy full-body procedure](references/gate-map.md#legacy-semantic-invocation).
3. Audit and register the semantic artifact unchanged with `finalize-semantic-return`
   and the matching baseline. Use `role-boundary finish` for explorers and
   threshold reviewers. A boundary violation blocks activation and advancement.
   Root and downstream roles read the actual registered artifact. The specialist
   still owns readiness or the verdict.

## Intake

Confirm a concrete approved tool outcome. UX-only intent can suffice. Apply
the [intake authority guidance](references/gate-map.md#intake-authority).
Persist a complete artifact-contract `1.0` `build_request.yaml`. Cite original
intent, supplied handoffs and delegated decisions in `source_context`. Bind
local inputs by path and SHA-256. Record assumptions and blockers and set
`handoff.next_stage: contract`.

Choose a [request mode](references/gate-map.md#select-a-request-mode). For an
[exact-baseline revision](references/gate-map.md#exact-baseline-revision), carry
forward [prior local deltas](references/gate-map.md#carry-forward-unverified-local-deltas).
Stop on `FRESH_REQUIRED`. A fresh build requires a new request.

Default to control `1.2`. Select `1.0` or `1.1` explicitly only at creation.
Follow [initialization](references/gate-map.md#initialize-and-validate-intake)
and [intake advancement](references/gate-map.md#pass-intake-and-enter-contract).

## Contract

Assign `product_contract_agent` using the [contract adapter](references/contract-adapter.md).
Supply authorized original inputs, request version and hash, any handoff and
the resolved baseline for a revision. Contractor authors a full
`product_contract.yaml` with source-linked requirements and observable acceptance
checks for success, consequential boundaries and plausible wrong behavior.
Reject checks that depend on the report or release decision they help produce.
For a revision, apply [complete delta coverage](references/contract-adapter.md#exact-bounded-revision-control).

Register the contract, check that consumed inputs are current, then run
`validate-contract`. Implement only after `PASS` or `PASS_WITH_ASSUMPTIONS`.
Carry assumptions into the brief. Follow
[contract advancement](references/gate-map.md#pass-contract-and-enter-repository-analysis).

## Repository analysis and implementation

- Inspect target paths, conventions and constraints. Record the implementation
  boundary and evidence. Use an [audited read-only explorer](references/gate-map.md#read-only-explorer-on-all-supported-controls)
  for a concrete question when capacity permits. [Pass repository analysis](references/gate-map.md#pass-repository-analysis-and-enter-implementation).
- After contract readiness and before editing, apply the
  [delegation policy](../../delegation-policy.md#governed-implementation).
  Give each worker agreed interfaces, relevant REQ/ACC IDs, exclusive files, an
  isolated workspace and a testable integration result. Root works on
  complementary tasks, then integrates and tests the official tree.
- Choose cohesive boundaries for independently changing responsibilities such
  as computation, validation, orchestration, rendering and persistence. If a
  module would combine three or more, split it or record why a cohesive module
  suits the design. Record reversible, intent-preserving choices as
  `AGENT_DECIDED`. Update required user documentation and revision history.
- For new or changed executable behavior, write or adapt acceptance tests
  before production edits. Run them against the pre-change implementation and
  retain the expected RED and its reason. Fix infrastructure failures before
  interpreting RED. If a test already passes, record whether the behavior
  exists or the assertion misses a plausible wrong implementation.
- After editing, rerun the same assertions for GREEN. Integrate positive,
  falsifying and applicable regression cases. Use the contract's named method
  for non-executable checks. Pass implementation with a fresh immutable
  [test attempt](references/gate-map.md#run-tests-and-pass-implementation).
- Keep implementation current through
  [candidate packaging and inspection](references/gate-map.md#package-and-inspect-the-candidate)
  and [harness preparation](references/gate-map.md#prepare-verification-evidence).
  Assess [optional documentation work](../intent-tool-pipeline/references/optional-workflows.md)
  before packaging. A documentation revision requesting verified release
  follows the same gates.

## Verification

After the harness passes, enter verification `IN_PROGRESS`. Assign
`independent_verifier` with the [verification adapter](references/verification-adapter.md)
and exact candidate and evidence identities. The Verifier assesses every
applicable requirement. Register `verification_report.md`, then
[record the verdict](references/gate-map.md#produce-the-report-then-set-verification-status).
Release requires `READY` with all applicable requirements `PASS`.

## Repair or reassessment

- For `1.1` and `1.2`, [reserve one of four initial rounds](references/gate-map.md#reserve-before-modification-complete-after-the-fresh-verdict)
  before requesting or making subject changes after a terminal verdict, including
  a prior PASS. [Evidence-only recovery](references/gate-map.md#recover-evidence-with-the-subject-unchanged)
  adds no round when the subject's unchanged identity is established.
- At `REPAIR_LIMIT_EXHAUSTED`, [audit an independent process review](references/gate-map.md#stop-at-exhaustion-and-review-the-process)
  and retain [explicit user approval](references/gate-map.md#obtain-and-retain-the-actual-user-decision)
  before adding a finite allowance.
- Legacy `1.0` permits [up to two eligible repair attempts](references/gate-map.md#repair-an-eligible-failure)
  and has a [separate prior-PASS reassessment](references/gate-map.md#reassess-a-prior-pass-before-completed-release).
  Never retry the same basis or reset a repair ledger. After subject changes,
  rerun affected tests, rebuild and inspect the candidate, prepare fresh harness
  evidence and obtain a new independent verdict.

## Release

Use the [release sequence](references/gate-map.md#release-sequence) to reconcile
the exact verified bytes and evidence. Changes require revalidation before
release. Completed releases are immutable. Use the
[completion report](references/completion-report.md) for delivery, escalation or
cancellation. For a released run, store it at `50_release/completion_report.md`
and cite it in the handoff. Record actual user acceptance, or report delivery
as awaiting approval.

Before pausing at any stage, validate and record `next_allowed_action`, active
identities, blockers, approvals and bounce-backs.
