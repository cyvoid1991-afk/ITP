# Changelog

## 2026-12-12 - Check Claude Code migration support in both distributions

The ITP and public inventories now include the migration guide and its
dependencies. Regression tests check both lists against the project skills
and run the static migration check after verifying each extraction. Both
previously failing distribution tests passed. The two packaging suites
passed 55 cases on Linux and skipped two Windows junction cases. The archive
format and pipeline controls are unchanged. Native Claude Code was not run.

## 2026-12-03 - Clarify intent review before build intake

The workflow, setup guide and framework index explain when Root asks for a
user decision, returns a review, or starts an authorized build. The Contractor
judges contract readiness during the build. This documentation update follows
the existing skill and preserves the build request format.

## 2026-11-30 - ITP-20261130-COMPACT-GUIDANCE - Load instructions by stage and assignment

Root has a stage index, keeps implementation and RED/GREEN rules in the entry
skill, and opens command, repair or recovery sections at the relevant decision.
The entry dropped from 4,467 to 1,224 whitespace-delimited words. Four default
new-product intake sections add 370 body words. The complete command reference
grew from 4,485 to 5,008 words. These counts cover the skill and command map,
excluding other policies, original intent, state and product evidence.

For control 1.2, both registered and general-purpose specialists normally call
`load-role-assignment --view role`. They receive original role text, applicable
procedures, inputs, output permissions and the result binding. Product roles
receive four procedure bodies and threshold review receives two. Omitting the
view preserves the full response shape. The runtime still authenticates every
bound asset. Existing in-flight assignments retain the procedure-drift rules.

In a prepared-request exercise, the same fresh Contractor assignment returned
608,776 bytes in the full view and 34,937 in the role view. Product verification
returned 610,326 and 35,875 bytes. The pre-revision full responses in the
earlier exercise were 663,776 and 660,593 bytes. Sizes use the same indented
JSON evidence-file format. They measure reading payload, not token use or cost.
The earlier completed run passed read-only validation under the revised
installation. The full framework suite passed 723 tests with seven
Windows-specific skips.

Two isolated runs used the same approved prepared request and 19 acceptance
checks. The original product passed independent verification and release. Root
withdrew an earlier Verifier assignment after a disclosed temporary write
outside its allowed probe directory. The replacement verifier's initial report
was rejected because its status included punctuation. The template now shows
a status on its own line, and the reassigned Verifier retained its judgment on
the same candidate. The gate admitted the corrected report.

In the separate negative control, Root disabled a plotted mask in a disposable
copy while preserving the numeric measurements. The original 21 tests passed.
Independent checks on the saved and live views failed two requirements and the
release command refused the candidate. Root recorded one repair round: a new
regression failed against the defective renderer, then the repaired package
passed all 22 tests. The Verifier confirmed the mask coordinates at two margins
and across a phase wrap. All 19 requirements passed and the release gate opened.
An earlier browser probe left a process-relative socket alias; the audit
rejected that submission. Root contained the alias and retained the audit.
The external source repository and its products stayed outside this revision.

## 2026-11-30 - ITP-20261130-CURRENT-PIPELINE - Unify intake, execution and evidence

The initializer creates intake, contract, execution, verification and release
directories. It authenticates the active request and enters the contract from
either a direct request or prepared source material. The runtime enforces one
stage sequence. Registration, repair, revision baselines and independent
verification retain their separate controls. The current installation accepts
control revisions 1.0, 1.1 and 1.2 on this layout. Use the previous checkout
at `4371cc1` to read runs created under the previous layout.

The Contractor defines an acceptance method for each requirement. Its registered
profile selects `gpt-6.2-astra` with high effort. Root selects an available
executor and its model when the host supplies a general-purpose agent.
The role assignment loads the same semantic instructions in either case.
The distribution inventories contain the current skills, templates and tests.
The public build test stages the inventoried publication inputs and verifies
a second build from the extracted ZIP against its recorded provenance.

A live prepared request entered contract with two distinct general-purpose
executors. The Contractor linked 17 requirements to acceptance methods. Root
repackaged 25 previously shipped files as the first candidate. All 21 packaged
tests passed. The Verifier identified a missing plot annotation and returned
NOT_READY. The release gate rejected the candidate. A regression test reproduced
the defect in a disposable copy. The corrected package passed all 22 tests,
in each of two clean-extraction runs. The same harness exercised the loopback
viewer and a synthetic benchmark with 1,000,001 samples per CSV.

The Verifier inspected the repaired plots in Chromium and passed all 17
requirements on the new archive. Release and final run validation passed.
The exercise used synthetic input and kept the external source project intact.
The ITP suite passed 717 tests and skipped seven platform-specific cases.

## 2026-11-29 - ITP-20261129-SHARED-ROLE-INSTRUCTIONS - Bind the original role instructions

The Contractor and Verifier skills each hold the full role instructions formerly
embedded in that role's TOML. A registered agent reads this document on entry.
For control 1.2, the assignment loader returns the same document and SHA-256
to registered and general-purpose executors. Threshold review uses the Verifier
document. Each executor still receives its assigned procedure, inputs and output
path. Previous assignments and receipts retain their recorded registry revision
for validation and replay. [Binding and recovery](docs/contracts/procedure-binding.md)

The full suite passed 737 tests and skipped seven. The three failing packaging
checks also failed on main at `5a2dad7`. All seven fresh public-seed checks
passed. With custom registrations removed from the extracted bundle, direct
and prepared general-purpose CLI fixtures both reached release. Removing the
Contractor instructions blocked the next assignment and named the missing
file. The earlier live run validated under its original registry and both
committed receipts replayed without changing any files. Executor parity was
checked through the assignment loader and simulated host dispatch.

## 2026-11-29 - ITP-20261129-B-ONLY - Retire Workflow A and assign acceptance design to the Contractor

**Entry and compatibility.** New runs on control 1.0, 1.1 and 1.2 start at
`handoff.next_stage: contract`. Prepared inputs enter through `source_context`.
The initializer rejects a missing route or a request to start framing. The
runtime closes framing assignments, submissions and retries, and the Realizer
skill and role definition have moved outside active discovery. Historical
receipts can be validated or replayed. A run with a completed and registered
frame can proceed to B and retains the frame's original bytes and identity.
An unfinished A run remains available for inspection. A regression fixture
from the prior revision exercises replay and rejection of a pending submission.

**Acceptance ownership.** For each requirement the Contractor specifies the
input, observable pass and failure conditions, and evidence in the linked
acceptance record. The implementer translates these checks into executable
tests and observes the expected failure before implementing the behavior
change. The independent Verifier checks the actual package and whether the
assertions accept the full range permitted by the contract. The adapter gives
a worked example and cites the Superpowers planning and TDD procedures.
[Contract procedure](../../.agents/skills/build-tool-pipeline/references/contract-adapter.md)

**Live cloud check.** A prepared handoff entered B directly. Two different
general-purpose agents served as Contractor (`/root/contractor`) and Verifier
(`/root/verifier`). A worker (`/root/fixture`) wrote the packaged test while
Root implemented the CLI and its documentation. The test rejected an extra LF
and then passed with the allowed unterminated output. The Verifier executed
the extracted CLI twice, ran its packaged tests and passed all six requirements.
The verification gate, release gate and final run validation passed.

| Registered evidence from the prepared handoff | SHA-256 |
| --- | --- |
| Product contract | `a0d664094acda49420b428a689185308cd0fdf20032b9368c3236a7f46fbc158` |
| Candidate ZIP | `372f11a23a9562e864806608385bcf25b918a7028b44d688ee4f426391435153` |
| Verification report | `d72c566020acc478688879a4c74b57e3ab37c69f276e6cb9a394673b27ebb902` |

**Simulated inputs.** The Verifier separately exercised the packaged assertions
with 256 simulated pairs of process results. All three matching allowed outputs
with two zero exit statuses passed. The remaining 253 pairs failed.

**Regression checks.** The full suite had 729 passes, seven skips and three
failures. Main at `5a2dad7` had 702 passes, seven skips and the same three
failures. Two distribution tests encounter links to historical Windows files
outside their inventory. The third detects changes to a tree that carries the
original public seed's provenance. All seven public-seed tests passed in a
fresh source snapshot. Four smoke tests against its extracted bundle covered
prepared B admission, historical A receipt replay and pending A rejection.

## 2026-11-29 - ITP-20261129-B-DISPATCH - Audit explorers and bind Workflow B executors

On base `5a2dad7`, starting a control 1.2 explorer without an artifact failed
with `BOUNDARY_START` before the audit began. The same public CLI now returns a
baseline and finishes with `PASS` after read-only inspection. A protected state
edit produced `BOUNDARY_VIOLATION` and the audit restored the original bytes.
Requesting a semantic artifact as explorer failed before allocation.

A fresh 1.2 run selects host dispatch with `initialize_run.py --dispatch-root-id`.
Root records all implementation participants and provides the host observations
at assignment and return. Contractor and Verifier can each use the registered
type or a general-purpose agent. The procedure, submission and receipt checks
bind each verdict to the original contract and candidate. Root reads the live
agent inventory before splitting work and retains responsibility for integration.
[Invocation procedure](../../.agents/skills/build-tool-pipeline/references/invocation.md)

**Live cloud execution.** A disposable direct-B run used distinct general-purpose
instances. Root captured the dispatch identities from the host and matched each
return to the unchanged bytes in the assigned file. A worker wrote the packaged
test in isolation while Root implemented the CLI and documentation. Root integrated
the test and ran it against the product. The Verifier passed all five requirements.
The verification and release gates passed, followed by `validate-run`.

| Live evidence | Identity |
| --- | --- |
| Contractor, invocation `contract` | `/root/contractor`, general-purpose |
| Implementation and integration | `/root` implemented and integrated. `/root/fixture` implemented the packaged test. |
| Registered `product-contract@1` SHA-256 | `51ee8a13c4db241bcfbe53136ebbf111491f4ea84abf5e5dfb443c363fcce872` |
| Candidate ZIP SHA-256 | `97d5f19699085e2deb9d531ef07ee064ab6ff7168cd6ae648919da8062597a3f` |
| Verifier, invocation `verdict` | `/root/verifier`, general-purpose |
| Registered `verification-report@1` SHA-256 | `6992f1ac0b7eb7fe5f19e0e29450fc80859018dacd744d9f0ef848e6583ee192` |

An earlier live fixture omitted its package inventory decision. The Contractor
reported the supplied decisions and packaging rejected the missing approval.
The completed run started from a fresh request with an explicit fixture inventory.

**Fixture-simulated dispatch.** Direct and prepared entries, custom and mixed
executor pairs, unavailable or ineligible verifiers, mismatched returns, product
writes, and independent revalidation after repair have CLI regressions. The
repair fixture records a failed verdict, rejects the old assignment on the
repaired candidate, and passes verification with the new digest.

**Compatibility.** Workflow A keeps its existing role selection. Existing runs
keep their recorded protocol. A complete unmarked 1.2 fixture generated by
`5a2dad7` passed the new `validate-run` with byte-identical evidence. Use the
compatible installation for unfinished assignments whose procedure bytes have
changed. The original public seed retains its historical provenance.

**Checks.** The 29 focused admission, subject, explorer and procedure integration
tests passed. The full suite had 726 passes, seven skips and three failures.
On the fetched base it had 702 passes, seven skips and the same three failures.
Two distribution checks encounter historical Windows delivery links outside the
seed inventory. The public-seed rebuild check rejects modified source against
the original provenance. All seven public-seed tests passed from a disposable
fresh source snapshot with newly generated provenance.

## ITP-20261121-VERIFICATION-STATE - 2026-11-21 - Derive verification state from the active report

- A recorded terminal state could conflict with the Verifier's report.
  `update-state --to-stage verification --from-verifier` reads the active
  report and sets the stage and gate together. Explicit terminal requests
  must match the report under the shared Python transition as well.
- Existing controls still check report identity, coverage, candidate evidence,
  round counts and replay. A historical mismatch remains recorded. A conflicting
  terminal request cannot change that history. For bound control 1.2 runs,
  retain the compatible installation for recovery and issue fresh assignments
  for changed procedures before forward use.

## ITP-20261121-CANDIDATE-INSPECTION - 2026-11-21 - Inspect the generated candidate in the package command

- `package --inspect` passes the generated manifest to the existing inspector.
  The combined result identifies completed steps and any failing step.
  Creation invalidates the previous inspection before replacing a candidate.
  Standalone commands remain available for creation and for reinspection of
  the same archive. Independent verification and release follow their own gates.
- Tests compare archive, manifest and inspection evidence with standalone
  execution and cover inspection failure, interruption and retry.

## ITP-20261121-STAGE-OWNERSHIP - 2026-11-21 - Enforce implementation evidence and assign owner responsibilities

- The implementation gate and subsequent advancement into verification check
  the canonical passing test evidence and its plan binding. Root owns the
  test plan and integrated checks. The same conditions apply to prepared
  and Direct B intake.
- Realizer and Contractor resolve source-settled omissions and hand outstanding
  questions to Root with the evidence and consequences. Root resolves outstanding
  questions within delegated authority. A user-reserved material choice goes
  to the user, and the specialist updates its own artifact.
- Root may assign bounded implementation changes in isolated workspaces. For
  parallel work Root identifies an independent task and an observable integration
  check. Root owns changes to the official tree. An isolated live worker trial
  passed integrated empty, malformed and valid parser inputs. Specialist routing
  was checked through policy tests and scenario review.
- Verification across the five approved changes on 2026-11-21: 704 passed,
  7 skipped and 1 failed. The public-seed rebuild rejected the current tree
  against its historical provenance. The same test and diagnostic reproduced
  on pre-change commit `b363cfa`. The inventory build, extraction and
  document-link checks passed. The suite used simulated specialist returns.

## ITP-20261121-VERDICT - 2026-11-21 - Read Markdown verdicts from their declared fields

- A passing word in a rationale or evidence cell could advance a held result.
  Brief and report admission now require one leading status declaration.
  Requirement verdicts come from the named Status or historical Result column.
  A gate that requires an active artifact rejects an empty reference.
- Existing template and example formats remain readable. Previously ambiguous
  artifacts require a corrected owner submission for forward use. Control 1.2
  binds the changed procedures, so retain the prior installation for recovery
  and issue fresh assignments under the updated procedures.
- The two control and workflow test modules passed all 106 cases. CLI startup
  and the shipped template and example verdicts were also checked. The original
  public-seed rebuild check fails on the pre-change revision as well.

## DELEGATION-20261117-GPT62 - 2026-11-17 - Upgrade worker and custom agent models

- Align the pipeline worker rule with the shared policy by using
  `gpt-6.2-sol` at medium or high effort. The project default is
  `gpt-6.2-sol` at high effort. Active custom roles use GPT-6.2 in
  their respective model families and retain high effort.
- Existing run selectors and role boundaries are preserved. All 17 agent
  delegation policy tests passed. Live model dispatch was not tested.

## DELEGATION-20261104-WORKERS - 2026-11-04 - Synchronize worker policy

- Align the duplicate worker rule in AGENTS.md with the shared policy imported
  from Nexus_AI commit `5d4055e9b5059ee698808784f766b1ce7811b2fb`:
  Sol/Terra with medium/high replaces Sol/Luna with low/medium/high.
- Defaults, semantic roles, control revisions, state and release rules remain.
  Policy consistency, source correspondence, links and whitespace checked.
  Live dispatch and executable tests are NOT_RUN. Original seed metadata and
  release identities are preserved; root history records the source-only delta.

## ITP-20261101-PUBLIC - 2026-11-01 - Standalone public packaging profile

- Trigger: user requested a fresh public `ITP` repository and an installable
  framework ZIP, replacing the previous `ITP_public` repository.
- Add an explicit public packaging profile with standalone navigation, install
  guidance and source provenance. Preserve runtime/procedure behavior, the
  diagnostic profile and original 0.2.0 manifest evidence.
- Public candidate identity is separate from control revision 1.2. Legacy 1.0
  requires explicit selection; no existing run is migrated by installation.
- Actual validation, compatibility limits and remote publication status are
  recorded in `workspace/framework_development/public-completion.md`.


## ITP-20261101-DEFAULT12 - 2026-11-01 - Default new runs to control 1.2

- Trigger: explicit user direction after S7 to make `1.2` normal new development;
  legacy `1.0` is selected only when requested. Align CLI and Python defaults.
- Preserve explicit `1.0`/`1.1`, existing run records, original S0-S7 evidence,
  role semantics and all admission/round/verification gates. Retain a complete
  S7-compatible diagnostic installation before bound-procedure updates.
- Actual validation and limitations are recorded in
  `workspace/framework_development/aa-impl/d12-completion.md`; no release implied.

## ITP-20261101-ARTIFACT-S7 - 2026-11-01 - Activate selected new-run procedures

- Trigger: user requested S7 completion. Publish selected specialist submissions
  and Root-owned four-round operation; prefer explicit procedure-bound `1.2`,
  retain explicit compatible `1.1` and default legacy `1.0`.
- Update guidance/skills and initializer help, with the policy test's former
  trial-only assertions replaced by explicit-selection/no-migration guards.
  No control algorithm, role TOML, semantic schema or original evidence change.
- Bound procedure bytes change: retain a complete S6-compatible diagnostic
  installation, recover outstanding original transactions compatibly and use
  fresh owner assignments. Never rewrite original receipts or reset round history.
- The [S7 checkpoint](workspace/framework_development/aa-impl/s7-checkpoint.md)
  records actual checks, independent review, activation decision and limitations.
  No framework/product release, existing-run migration or extra-round authority.
- Verification: 636 source tests pass with five Windows symbolic-link skips;
  affected source and extracted suites each pass 147 with one skip. Fresh actual
  Realizer/Contractor/Verifier artifacts register unchanged; the Verifier's ten
  fixture requirements PASS. Extracted current CLI validates/replays the original
  run without mutation. All 19 procedures load; the 165-file diagnostic bundle
  rebuilds identically and discloses 58 source-only plus one template-context link.
  Preserved S5/S6 evidence covers unchanged scenarios; no performance benefit,
  cross-host guarantee or new real continuation approval is claimed.

## ITP-20261101-ARTIFACT-S6 - 2026-11-01 - Validate distribution and rollback

- Trigger: user requested S6 of the framework revision plan. Add an explicit
  distribution publication boundary and catalogue, compatible-runtime rollback
  instructions/tests, and real Windows junction admission checks.
- Preserve default 1.0, selected 1.1/1.2 semantics, roles, original plans, run
  identities, receipts and round history. No runtime migration or S7 activation.
- Verification: source and extracted maintained suites each pass 636 tests with
  five Windows symbolic-link privilege skips and one expected warning. Original
  WinError 5 failures are retained; a directly observed Visual Studio Code ZIP
  lock and unchanged-source system-temp reruns establish the environment
  disposition. No retry wrapper or relaxed assertion was introduced.
- Diagnostic distribution has zero undeclared missing links, 218 bundled link
  occurrences, 57 explicitly source-only references and one template-context
  reference. Nine CLI rollout/recovery and five real junction cases pass.
  The [S6 checkpoint](workspace/framework_development/aa-impl/s6-checkpoint.md)
  records review PROCEED to S7, exact identities, commands and limits.
- Diagnostic assembly is not a released framework archive or product release.

## ITP-20261030-ARTIFACT-S5 - 2026-10-30 - Bind procedures and exercise real-role integration

- Trigger: user requested S5 of the framework revision plan, including its design
  addendum. Add explicit control `1.2`, an installed-root procedure registry,
  retained original procedure bytes, read-only assignment loader, exact result/
  receipt linkage and current-procedure admission/forward checks.
- Preserve default `1.0`, supported `1.1`, semantic schemas, generic role bodies,
  original plans/protocol and historical receipts. Repair reservation can precede
  stale-procedure refresh; interrupted installed PREPARED work rolls back exactly.
- Actual exact roles own and register complete Direct B, prepared A-to-B and
  exact-baseline revision artifacts. A real negative verifier finding survives
  passing tests, then receives a grouped contract/code repair and fresh verdict.
  Four completed rounds permit ordinary release entry; a fifth request and a new
  invocation name cannot grant credit. Process review remains separate from
  product judgment and actual user continuation authority.
- Verification: final source-bound maintained suite 610 passed, 5 Windows symlink
  privilege skips, 1 distribution-link failure and 1 expected warning in 231.40s;
  no source changed during the check. Focused binding/control 78 passed and
  selected lifecycle integration 4 passed. Full evidence and exit decision are in
  the [S5 checkpoint](workspace/framework_development/aa-impl/s5-checkpoint.md).
- Limits: the existing distribution documentation-closure category remains,
  including links added by development records. S6 owns closure and operational
  rollback proof; S7 owns activation. No default change, migration, framework
  release or real user-product publication. Hashes/read reports do not attest
  model comprehension. Synthetic continuation approvals are explicitly fixtures.

## ITP-20261030-S5-DESIGN - 2026-10-30 - Supplement S5 design and acceptance

- Trigger: user requested development-document changes so S5 can design the
  agreed workflow-owned procedure binding and subagent loading approach.
- Add the [S5 design addendum](workspace/framework_development/aa-impl/s5-design-addendum.md)
  and required resume navigation. S5 begins with contract design, then bounded
  implementation/verification before its original integrated scenarios.
- Define P1-P7, admission/transition rejection cases, ownership and evidence limits,
  and decisions for version selection, trusted roots, result encoding and recovery.
  Preserve original plans, protocol, S4 completion and reusable agent semantics.
- Verification: local links, protected-file identity and diff whitespace checked.
  Runtime tests NOT_RUN; no executable or runtime-policy change. This records
  future requirements, not S5 execution, a new protocol version or activation.

## ITP-20261030-ARTIFACT-S4 - 2026-10-30 - Align conditional specialist procedures

- Trigger: user authorized S4 and explicitly required semantic instructions to
  remain reusable outside this pipeline. Preserve all three normalized semantic
  bodies and generic contract/verifier skills. Separate task-scoped exact output
  from semantic judgment, parent registration and ordinary read-only behavior.
- Update three role configurations, A/B procedures/adapters, delegation and
  consumer guidance, relevant policy tests and explicit distribution inventory.
  Selected isolated trials use assigned files and expected digests; legacy calls
  retain complete-body returns. Root reads actual artifacts without routine
  transcription or duplicate specialist judgment. Four-round/review procedure
  follows S3 without changing its controls or authority.
- Compatibility: models, effort, no-delegation, verifier independence, original
  plans/protocol, initializer default, runtime code, existing runs/releases and
  unrelated roles are preserved. Current role permissions inherit the parent;
  retained sandbox metadata is not claimed as separate OS enforcement.
- Verification: final full suite 553 passed, 5 skipped, 1 distribution-link
  failure, 1 expected warning in 182.45s. Three exact roles loaded new instructions,
  answered ordinary tasks, and each wrote one canary with a clean boundary audit.
  Source review PROCEED. Final scoped checks and complete evidence are indexed in
  the [S4 checkpoint](workspace/framework_development/aa-impl/s4-checkpoint.md).
- Limits: canaries have synthetic prerequisites and no semantic registration;
  S5 must prove production-adapter/integrated behavior. S6 distribution closure
  and S7 activation remain pending. New report links add omissions within the
  existing distribution failure category; no whole-framework PASS is claimed.

## ITP-20261030-ARTIFACT-S3 - 2026-10-30 - Implement round lifecycle and continuation

- Trigger: user requested the next stage after S2. Implement audited terminal
  snapshots, one existing counter with an immutable round ledger, exact replay,
  grouped contract/code modifications, unchanged-subject evidence recovery and
  the initial four-round ceiling for explicitly selected revision 1.1.
- A prior PASS/incomplete release may enter counted repair with a recorded
  request; release authority is invalidated until fresh verification. Old report
  coverage remains bound to its original contract during a requirement revision.
  Fresh stale-subject reports reject; failed inconsistent candidates can enter
  counted repair without falsely qualifying as unchanged evidence recovery.
- Add exact-file threshold process review and attributed finite user approval
  through existing boundary/bounce-back interfaces. Duplicate resolution cannot
  add credit; repeated exhaustion requires another review and explicit approval.
  Retain original plans/protocol, with a separate authenticated recovery-lineage
  clarification resolving the D5/D6 interaction without widening authority.
- Compatibility: legacy default 1.0, semantic schemas, stage/gate meanings,
  configured roles, historical runs/releases and original evidence are unchanged.
  S4-S7 and operational activation remain pending. Explicit inventory includes
  the new runtime/test dependencies; no release archive is published.
- Verification: final full suite 537 passed, 5 skipped, 1 failed, 1 warning in
  186.17s; 93 new passing cases. Only existing distribution-link failure category
  remains (tested archive: 30 occurrences / 13 targets). Extracted commands and
  manifest verification pass; read-only source review PROCEED. Symlink coverage
  and distribution closure remain open, and direct external source timing still
  depends on attributable evidence and trusted Root orchestration.
- [S3 checkpoint](workspace/framework_development/aa-impl/s3-checkpoint.md) records
  exact tested source, superseded attempts, corrected findings and S4 resume.

## ITP-20261029-ARTIFACT-S2 - 2026-10-29 - Implement bounded submission and recovery

- Trigger: user requested S2 of the staged agent-owned artifact revision.
  Implement explicit boundary revision 1.1 selection, exact per-invocation
  artifact assignments and mandatory current input identities.
- Finalization binds expected/captured/originally audited bytes, commits producer
  receipts with canonical references, and retains write-ahead recovery evidence.
  Interrupted attempts restore recognized prior bytes or recover their receipt;
  historical replay never reactivates a superseded artifact. Selected persist
  bypass and conflicting replays reject; a retry preserves prior outcomes.
- Add policy/pending-transaction checks before existing run-mutator side effects,
  with authenticated audit and transaction recovery exceptions. Extend the
  explicit inventory for new runtime helpers, focused tests and protocol docs.
- Compatibility: default 1.0, semantic schemas, gate meanings, role permissions
  and existing run/release identities remain unchanged. Revision 1.1 is limited
  to S2 submission fixtures; selected terminal verification, repair and release
  are blocked until later stages implement the agreed lifecycle. Both plans and
  the frozen S1 protocol are unchanged; no new normal stage/gate is introduced.
- Verification: full suite 444 passed, 5 skipped, 1 failed, 1 warning in 88.99s.
  Skips require Windows symlink privileges; the remaining failure is distribution
  document-link closure (tested inventory: 29 occurrences / 13 targets). Actual
  process-exit recovery, three artifact types and review regressions pass.
  Read-only code review has no blocking finding; extracted CLI dependencies load.
  No whole-framework or distribution-ready PASS. See the
  [S2 checkpoint](workspace/framework_development/aa-impl/s2-checkpoint.md).

## ITP-20261029-ARTIFACT-S1 - 2026-10-29 - Freeze minimal control protocol

- Complete user-authorized S1 design. The subsequent user decision requires
  independent review and user approval before a finite additional round allowance.
- Freeze D1-D7: one boundary-control selector, bounded file/input assignments,
  captured-byte digest/receipt recovery, existing repair counter plus lifecycle
  records, evidence recovery, threshold approval and explicit staged activation.
- Preserve semantic schemas, current gates, legacy default and existing runs.
  New fields/arguments are documented implementation obligations, not active APIs.
  Both plans and executable/config/test files remain unchanged.
- Verification: source-bound inspection, two read-only design reviews and their
  resolved recovery/scope clarifications, local links and whitespace. Runtime
  and live-agent acceptance remain NOT_RUN. S0 baseline limitations still apply.
  See the [protocol](docs/contracts/agent-artifact-protocol.md) and
  [S1 checkpoint](workspace/framework_development/aa-impl/s1-checkpoint.md).

## ITP-20261029-ARTIFACT-S0 - 2026-10-29 - Establish revision baseline

- User authorized the first staged implementation step. Complete S0 source
  identity, environment validation, regression baseline and failure analysis;
  retain the [execution checkpoint](workspace/framework_development/aa-impl/checkpoint.md).
- Full suite: 338 passed, 4 skipped, 1 failed, 1 warning. Distribution extraction
  has 19 missing link occurrences / 10 immediate targets at the tested identity.
  Ordered harness context/recovery probe: 7 passed.
- Prior missing-handshake failure is traced to Windows error 5 during evidence
  directory promotion. It did not recur; underlying cause remains unresolved.
  No tests or runtime controls were changed to obtain these results.
- Outcome: PROCEED to S1; no whole-framework PASS or activation. Preserve both
  plans unchanged. Scope is retained evidence, index and history; compatibility,
  role permissions, existing runs and release identities remain unchanged.
- Verification: source/plan hashes, logs, omission inventory, checkpoint review,
  local links and whitespace. Symlink coverage remains unavailable on this host.

## ITP-20261029-ARTIFACT-IMPL - 2026-10-29 - Plan staged implementation and resumption

- User requested a separate implementation companion following the readiness
  review. Define S0-S7 with bounded source changes, preserved gate/evidence
  meanings, technical decision records, review exits and resume conditions.
- Preserve revision plan 1.2 byte-for-byte. Add the companion and index/history
  entries only; runtime sources, role permissions, schemas, runs and releases
  remain unchanged. Implementation has not started.
- Retain the observed readiness baseline: 337 passed, 4 skipped and 2 failed;
  the harness failure passed alone. These are prior observations, not new
  implementation acceptance or a green full-suite result.
- Verification: documentation review, local links/source paths, acceptance
  mapping, parent hash and whitespace checks. No runtime tests were repeated
  for this documentation-only change. Exact protocol and continuation authority
  remain explicit implementation-stage decisions. See the
  [implementation companion](workspace/framework_development/agent-artifact-implementation-plan.md).

## ITP-20261028-AGENT-ARTIFACTS-R2 - 2026-10-29 - Recenter delegated completion and iteration rounds

- User-requested replanning restores the original objective: specialists complete
  their assigned stages, reducing Root overlap; users focus on intent, expected
  usage experience and actual-use feedback while agents handle delegated work
  and evidence traceability.
- Replace proposed general repair accounting with Root-owned post-verification
  rounds: modification/request through re-verification counts once regardless of
  failed-item count, with a maximum of four. Initial intent/contract iteration
  is excluded. Retain threshold review, early escalation and existing gates.
- Scope is plan 1.2, its index and history records only. Runtime behavior, shared
  instructions, role permissions, runs and releases remain unchanged. Lifecycle,
  recovery and review-resumption details remain open; implementation NOT_STARTED.
- Verification: documentation consistency, local-reference/path and whitespace
  checks; current initializer/state compared. Runtime, live-agent and performance
  checks remain NOT_RUN. Documentation checks used native PowerShell after the
  repository Python environment failed to launch. See the
  [restated plan](workspace/framework_development/agent-artifact-revision-plan.md).

## ITP-20261028-AGENT-ARTIFACTS-R1 - 2026-10-29 - Revise the artifact and correction plan

- Record the user's four-attempt automatic-correction limit followed by separate
  review, plus Root's early user escalation for non-progress or anticipated
  changes to agreed intent, in plan revision 1.1. Clarify consumer duties while
  retaining the three-role artifact-production scope and existing release gates.
- This is a plan-only revision, not an activated repair policy. Current executable
  two-attempt behavior, role permissions, legacy runs and released evidence remain
  unchanged. Counting events, reviewer selection and continuation authority are
  explicit Phase 1 decisions; do not infer an unlimited retry or counter reset.
- Verification: source/document comparison, local-reference and whitespace checks.
  No runtime tests rerun for this documentation change; new behavior is NOT_RUN.
  Decisions, acceptance cases and limitations are retained in
  [the revised plan](workspace/framework_development/agent-artifact-revision-plan.md).

## MINOR-PKG-20261023 - 2026-10-23 - Local minor packages and future intake linkage

- Permit qualified local patch/full delivery and package-only requests without
  conferring verified release or exact-baseline status. Existing authoritative
  tool locations remain in place; new ITP product defaults are unchanged.
- Add `minor_delivery.py`, reusable record/intake/target check modules and the
  minor skill's local-delivery contract. Check exact ZIP inventories and bytes,
  source/evidence identities, mandatory outcomes, semantic review disposition,
  discoverable history links and coherent known/resulting patch states.
- Initializer checks discovered records against existing hash-bound request
  source context and retains `00_intake/minor_delivery_intake.json`. No new
  governed artifact, run-state field, stage, baseline rule or dependency is added.
- Include reusable files in the framework source inventory. Preserve original
  source-import manifests, baseline resolver, historical runs and release archives.
- Actual checks, independent review/repairs and limitations are retained under
  `workspace/framework_development/minor-package-implementation.md`. VERSION stays
  0.2.0; this is a maintained framework revision, not a new distribution release.

## AGENT-20261011-CIS - 2026-10-11 - Framing role consolidation compatibility

- Follow the user-authorized registration of `collaborative_intent_shaping_agent`
  and retirement of both prior framing roles. Update policy tests, source inventory
  and current invocation guidance; preserve A/B role selection and historical
  owner schemas, validators, evidence hashes, release archives and original manifests.
- Historical runs requiring a fresh `problem_framer` invocation are blocked
  pending explicit migration/restoration. The successor is not a substitute
  for that exact owner identity. No pipeline product release is claimed.
- Actual registration checks and limitations: repository revision
  `AGENT-20261011-CIS` and `develop/framing-agent/registration.md`.


## ITP-20261011-TRACK-RELEASES - 2026-10-11 - Track tool release archives

- **Conclusion and trigger:** honor the user's request to track `deliverables/` in Git by removing its directory-specific ignore rules and updating its README.
- **Scope and compatibility:** add the existing `discussion_capture-0.1.0.zip` and `plot-tool-0.1.0.zip` to the index. Archive bytes, release identities, runtime behavior, and other ignore rules are unchanged. Retained archives increase repository size.
- **Verification:** confirm both ZIPs are indexed, no files in `deliverables/` remain ignored, and the scoped diff passes whitespace checks. This tracking change does not reverify the releases; executable tests are not applicable.

## ITP-20261010-HARNESS-REFS — 2026-10-10 — Include workflow evidence procedure

- **Conclusion and trigger:** include Apply Harness 2.1's workflow procedure and structured-record example in the repository source bundle so the skill's new local references resolve after distribution.
- **Scope and compatibility:** add two entries to `packaging/itp/include-list.json`. Pipeline runtime, tool VERSION, historical manifests, existing runs, and released archives are unchanged. Shared skill behavior is recorded in root revision `HARNESS-2.1`.
- **Verification:** all 122 entries exist, are unique and sorted, and include every current Apply Harness file. Targeted distribution tests: 1 passed, 1 failed, 33 deselected. Source document links pass; extracted-bundle links fail on 11 references outside Apply Harness, all confirmed present in HEAD source text. Follow-up inspection confirms all five Apply Harness files are packaged byte-identically and their local links resolve. Whole-bundle verification remains FAIL; unrelated inventory omissions are not repaired by this scoped revision.
- **Limitations:** inventory maintenance is not a new release or evidence of live-agent workflow compliance.

## ITP-20261001-POLICY-REFS — 2026-10-01 — Include scoped repository policies

- **Trigger:** repository revision `POLICY-20261001-SCOPE` moves detailed common rules out of root `AGENTS.md`.
- **Change and scope:** add `.agents/delegation-policy.md` and `docs/engineering.md` to the source-bundle include list so root instruction links remain usable in a distributed repository seed.
- **Compatibility and trade-off:** preserve existing models, role boundaries, generated-path defaults, environments, and release procedures. Two additional documentation files are required by the root instructions; no runtime code, gates, tool version, historical manifests, or release records change.
- **Verification:** all 120 include-list entries exist, are unique, and remain sorted; local links and the moved-policy references pass. Existing delegation/distribution tests reported 51 passed and 1 skipped (symlink creation unavailable) using the repository virtual environment; the assembled repository bundle test passed. No full-suite or live-agent run was performed.
- **Limitations:** this inventory update is not a release or a live-agent verification claim. Previously recorded Windows archive-replacement failures remain outside this change.

## ITP-20261001-INTEGRATION — 2026-10-01 — Nexus_AI tool integration

- **Trigger:** make the pipeline one optional tool within an AX and AI native system research repository.
- **Behavior:** runtime moves to `tools/intent-tool-pipeline/`; shared skills and Codex definitions live at the repository root. CLI and initializer default to the tool project root regardless of caller working directory; explicit project-root overrides remain supported.
- **Components:** CLI defaults, skill initializer and guidance, role context, repository/tool policies, test discovery, setup documentation and bundle builder/verifier. Governed artifact schemas, ownership, gates and control-plane transitions are unchanged.
- **Compatibility:** existing tool-relative run/data paths keep their meaning. The original ZIP and source manifest remain provenance; no historical run or source-manifest hash was rewritten. New framework bundles carry the integrated directory layout and their own root manifest. This is a repository integration revision, not a new verified product release; the imported tool VERSION remains 0.2.0.
- **Verification:** root entry-point tests 5 passed; distribution tests 34 passed, 1 Windows symlink skip. Full suite: 267 passed, 4 skipped, 2 failed, with one expected duplicate-ZIP warning. Skills (9), TOML parsing, bundle integrity and local Markdown links passed. Original file inventory and manifest bytes were preserved.
- **Known failure and limits:** the same two Windows archive-replacement failures occur in the untouched 0.2.0 baseline (241 passed, 3 skipped, 2 failed), including outside the sandbox. They remain unresolved; see [repository history](../../CHANGELOG.md) for names. No live semantic-agent A/B delivery or POSIX validation was performed. A valid bundle is not evidence of a completed governed product release.

## 0.2.0 — 2026-10-01 — Initial Codex repository seed

- **Trigger:** package the Intent-to-Tool Pipeline as a Codex-ready repository seed.
- **Behavior and interface:** add a root operator guide, route skill, setup and workflow documentation, a selective `.gitignore`, a `VERSION` file, and a source-bundle verification step. Retain the existing Workflow A/B control plane, artifact contracts, role boundaries, and run-state paths.
- **Affected components:** repository seed documentation and skill overlay; existing framework source, roles, tests, and packaging scripts are assembled by the bundle builder.
- **Compatibility and migration:** new empty-repository extraction is the supported setup. Historical completed runs are not migrated or rewritten. Runtime support is Codex only; no alternate-agent adapter is asserted.
- **Verification:** a separately extracted candidate passed 243 tests with 3 Windows symlink-privilege skips using Python 3.11 and a fresh environment installed from `requirements-dev.txt`. Its expected duplicate-ZIP rejection fixture emitted one warning. CLI and initializer help passed. Manifest bytes, explicit inventory, local Markdown links, relocated example paths, and Git ignore behavior were checked. A separate read-only reviewer found no blocking packaging or control-plane defect; the reported documentation inconsistencies were corrected. The final documentation-only correction and this record are checked again during final extraction.
- **Packaging:** flat archive entries preserve dotfiles and Git-visible folder scaffolds; the explicit include list excludes products, generated runs and private inputs. The bundled builder supports the next framework release and the verifier rejects changed, missing or unexpected files before installation.
- **Limitations:** no new live agent-driven A/B product delivery was executed for this seed. POSIX setup examples were not executed. The bundle supplies source and operating instructions, not a completed tool release or an automatically configured Git remote. No project license has been selected; included third-party material must be reviewed before redistribution.
