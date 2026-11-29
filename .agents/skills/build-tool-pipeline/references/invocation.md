# Semantic Role Invocation Binding

## Workflow-owned assignment: selected 1.2 runs

For control `1.2`, including the new-run initializer default, mandatory procedure selection belongs to the control
registry. Root supplies task intent, authorized decisions and the exact boundary
assignment identity. The child loads [assignment-entry.md](assignment-entry.md)
and `load-role-assignment`, then reads the required procedures and actual inputs.
The [binding contract](../../../../tools/intent-tool-pipeline/docs/contracts/procedure-binding.md)
governs result metadata, admission, drift and replay. The selected file-writing,
compact-return, ownership and four-round rules below also apply to `1.2`;
references to `1.1` preserve that earlier protocol's unchanged behavior.
Use the mandatory procedure list returned by the loader. Missing or stale
mandatory binding blocks registration and forward use for every executor.
`ITP-20261101-DEFAULT12` (2026-11-01) is the user-authorized post-S7
new-run default override; follow the
[rollout procedure](../../../../tools/intent-tool-pipeline/docs/contracts/agent-rollout.md).

This reference applies to Workflow A, Workflow B and resuming their governed
historical runs. A custom role by itself does not select any of these workflows.
Root selects the applicable procedure and binds it in the invocation; the role
retains its independent semantic judgment and common runtime restrictions.

## Select and load the adapter

| Assignment | Governed role | Required procedure and adapter |
| --- | --- | --- |
| Workflow A or scoped realization return | `intent_realizer` | [intent-realization](../../intent-realization/SKILL.md), including its Governed run adapter |
| Prepared or direct Workflow B contract | `product_contract_agent` | [author-product-contract](../../author-product-contract/SKILL.md) and [contract-adapter.md](contract-adapter.md) |
| Workflow B verification or revalidation | `independent_verifier` | [independent-verification](../../independent-verification/SKILL.md) and [verification-adapter.md](verification-adapter.md) |
| Unmarked historical run with the recorded framing owner (fresh invocation blocked: retired role) | `problem_framer` | [problem-framing](../../problem-framing/SKILL.md) and [framing-adapter.md](framing-adapter.md) |

The `problem_framer` registration is retired. Historical artifact validation
retains its identity, but a fresh invocation is blocked pending explicitly
authorized migration or restoration. Do not invoke the successor under the old
name or relabel historical evidence. Workflow A continues to require its exact registered role.

Root names the required procedure and adapter in each invocation or follow-up.
The agent reads the relevant documents before producing its governed return.
Loading one role's adapter does not require loading the other roles' adapters.
An unavailable required adapter blocks affected governed work; do not substitute
ordinary output or a different role. Existing artifact schemas and templates
remain authoritative for exact field names and report structure.

## Select Workflow B executors

For direct or prepared B, inspect the host's callable types and live thread
capacity before initializing the run. Select each role independently. Use the
registered `product_contract_agent` or `independent_verifier` type when callable.
A host that lacks either type may use its `general-purpose` type for that role
on a dispatch-bound run. A mixed pair is supported. Budget for two distinct
host agent identities, even if the roles run sequentially. Check the actual
assigned-file capability and keep optional workers within the remaining budget.

A reusable agent must be compatible with the same role and currently eligible.
Read its host identity from the dispatch or retained host session. Require a
Verifier context separate from Contractor and all implementation work. Exclude
Root and every agent that implemented, integrated or repaired the candidate.
A new invocation, role label or prompt does not make a reused implementation
thread independent. An eligible separate instance of the same model can verify.
Use the same independence rule for a threshold process review. Keep all semantic
executors within the assigned write boundary and prohibit them from delegating
further. If no eligible Verifier is available or its identity cannot be
established, record the reason in the existing implementation notes. Verification
remains pending and the release gate stays closed.

### Opt in and retain host dispatch evidence

For a fresh direct or prepared control `1.2` run, pass
`--dispatch-root-id <host-root-agent-or-thread-id>` to `initialize_run.py` to
select the dispatch evidence protocol. On a combined A-to-B run, select it
when initializing the run that will carry the prepared handoff. It governs the
B assignments and both executor types. A fallback executor requires a
dispatch-bound run. Resume an existing run with its recorded selector and,
when needed, a compatible installation that can recover its original procedure
bytes.

Root records its own host identity at initialization. Before each agent starts an
implementation, integration or repair activity, record the host-issued identity
with `record-participant --run-dir <run-dir> --agent-id <host-id> --activity
<implement|integrate|repair>`. Include Root and all contributors, even if Root
later applies their changes. Reserve a separate eligible Verifier instance for
the resulting candidate. Record the repair participants before editing and
prepare new candidate and harness evidence before revalidation.

For each governed B assignment, Root follows this order:

1. Allocate or resume the selected agent in a waiting state before giving it
   work or write permission. Retain the host-issued identity and callable type.
   Save the evidence below as a Root-controlled project-relative JSON file
   outside the run and product trees. Use the host dispatch response or
   equivalent host evidence, so self-description from an agent cannot establish
   its identity. If the host cannot establish the agent identity and type,
   record the blocker and stop the assignment.

   ```json
   {
     "run_id": "<recorded-run-id>",
     "role": "product_contract_agent",
     "invocation_ref": "<unique-invocation>",
     "agent_id": "<host-issued-agent-or-thread-id>",
     "executor_type": "general-purpose"
   }
   ```

2. Start the audit using the governed role and `--dispatch-ref
   <project-relative-dispatch.json>`. For a product artifact, pass its normal
   `--artifact`. For threshold review, pass the normal `--review-event`.
   Give the bound assignment only to the identified agent. Require it to use
   [assignment-entry.md](assignment-entry.md), read the assigned procedures and
   actual original inputs, and write only its exact assigned result and any
   permitted isolated probes.
3. Check the host-routed reply against the assigned identity and invocation.
   Save a separate Root-controlled return JSON with the same five fields and
   `content_sha256` for the returned file. Use the actual sender identity and
   executor type from the host. For product artifacts, pass `--return-ref
   <project-relative-return.json>` to `finalize-semantic-return` with the exact
   assigned source and expected digest. For a threshold process review, pass it
   to `role-boundary finish`. Keep the evidence available for validation.
4. Read the registered bytes and receipt. For a product verdict, the receipt's
   `dispatch` binds the exact registered contract (`contract_sha256`) and
   candidate archive (`candidate_sha256`). Apply the existing readiness,
   boundary and verification gates. Return any findings to the implementation
   team and revalidate against the newly identified candidate after repair.

For example, from `tools/intent-tool-pipeline/` on POSIX, initialize a direct or
prepared run after checking capacity:

```sh
../../.venv/bin/python ../../.agents/skills/build-tool-pipeline/scripts/initialize_run.py \
  --format json --request "<request>" --dispatch-root-id "<host-root-id>"
```

Then capture the waiting Contractor's dispatch, start its assignment, and
finalize after its host-routed return:

```sh
../../.venv/bin/python pipeline_ops.py --format json role-boundary start \
  --run-dir "<run>" --role product_contract_agent --invocation-ref "<invocation>" \
  --artifact product_contract --dispatch-ref "<dispatch-json>"

../../.venv/bin/python pipeline_ops.py --format json finalize-semantic-return \
  --run-dir "<run>" --role product_contract_agent --invocation-ref "<invocation>" \
  --artifact product_contract --baseline-sha256 "<start-baseline-sha256>" \
  --source "<assigned-submission-path>" --expected-source-sha256 "<submission-sha256>" \
  --return-ref "<return-json>"
```

For product verification, use `independent_verifier`, `verification_report`
and the separate Verifier's dispatch and return evidence. On Windows use
`..\..\.venv\Scripts\python.exe` and PowerShell line continuation.

## Select the governed transport

**Control.semantic_role_boundary: "1.1" or "1.2" selects agent-authored
submissions. Normal initialization selects "1.2" for new runs.**
Explicit `--control-revision 1.0` selects a new legacy run; explicit `1.1`
remains compatible. Read the maintained agent-artifact protocol
and round-recovery clarification under tools/intent-tool-pipeline/docs/contracts/.
Never infer selection from a role name, a file, a requested limit or schema_version.
Do not upgrade an existing run or strip its marker for rollback.
Missing `1.2` dependencies or failed binding gates block affected work; do not
fall back to `1.0` or `1.1` to bypass them.

| Invocation | Owner-authored output | Root action |
| --- | --- | --- |
| Ordinary reusable role or another procedure | Calling task's useful return format and authorized boundary | No pipeline procedure is required solely by role selection |
| Governed legacy control "1.0" or supported historical run | Complete semantic body returned to Root; existing read-only/probe allowances | Save the exact returned body separately and finalize through the legacy interface |
| Selected artifact invocation "1.1" / "1.2" | Complete semantic file at the exact start-result submission_path; compact identity/status return; "1.2" adds exact procedure binding | Register the same bytes with their expected digest, read the canonical artifact, then apply readiness gates |
| Selected threshold process review | Only the exact review_path returned for --review-event | Finish the audit; obtain a specific actual user response before resolving a finite allowance |

The reusable roles and generic author-product-contract / independent-verification
skills retain their own semantic judgment and ordinary operation. These governed
adapters select transport and execution only when explicitly bound to a run.
They do not make the semantic instructions depend on this pipeline.

## Bind the current task

Supply the judgment requested, current stage and scope; original intent and
approved source references; delegated choices and unresolved decisions; exact
current artifact and baseline identities when required; expected complete artifact
and canonical path/version; Root registration/activation ownership; and the
role-boundary invocation reference. For selected control "1.1" or "1.2", also supply the
start result's exact submission_path, derived artifact version, assigned input
identities, round_number and baseline_sha256. The canonical metadata path remains
the existing active path; it is different from the assigned submission file. For Verifier also supply the authorized isolated evidence
path, candidate identities and completed harness evidence required by its adapter.
Use actual inputs, not a summary that replaces authorized source meaning.
Selected mandatory inputs are captured by the command; repeat --input-ref for
additional local files actually supplied. Hash binding does not prove reading:
each role reads the authorized original sources and registered upstream bodies.

The selected role writes the complete current file, including BLOCKED or
UNVERIFIED content when that is its judgment, at the assigned submission_path.
It returns the actual path, artifact ID/version, content SHA-256, invocation,
status, inputs read, unresolved items and evidence references. Do not return the
body for Root to transcribe. Do not write canonical artifacts, prior submissions
or control state. Selected Verifier probes use only its assigned invocation
directory; threshold process review has no probe-parent grant.

Root compares the returned identity with the actual file and registers it through
finalize-semantic-return with --expected-source-sha256. Root then reads the actual
registered brief/contract/report; downstream consumers read the registered body
and its original sources rather than only the compact message. Registration is
not readiness. Do not routinely re-author or duplicate the specialist judgment;
check source/authority consistency, deterministic gates and unresolved decisions.
If the compact response is lost, recover the original receipt with the same
matching finalization request; never guess success, reactivate an old receipt or
create a corrected submission under an already consumed invocation.

The adapter specifies the repeatable protocol; the call supplies task-specific
values. Do not copy a second divergent protocol into each prompt. A resumed or
reused role receives fresh inputs and this binding again. Check its current
authority, eligibility and effective instructions.

Root follows [gate-map.md](gate-map.md) for role-boundary start, finalization,
validation and state advancement. The agent owns its semantic return; Root
persists it unchanged through the existing audited mechanism. A document or
an agent assertion alone does not establish an active artifact or a gate PASS.
The same rules apply to legacy owners selected by their recorded run state.

## Ordinary work and other procedures

For an ordinary assignment, provide the source, judgment scope and useful return
format. No build request, run state, REQ/ACC vocabulary, release package or
repository adapter is required solely because a custom role was selected.
The generic role skills may be used when their procedure helps the task.
Another workflow may supply its own procedure and acceptance baseline without
adopting this pipeline. These calls do not need pipeline role-boundary commands.

The role's read/write and no-delegation restrictions still apply. An ordinary
procedure may explicitly assign an exact noncanonical output file under the
generic role boundary without adopting this pipeline. Without such an authorized
output file or an isolated evidence directory, the Verifier remains read-only.
A different procedure cannot authorize changes to its verification target or
weaken independent judgment. Repository routing still determines where newly
authorized evidence belongs; general scratch evidence goes under test_workspace/.

If a governed run is active for the assigned scope, omitting its adapter or
calling the work ordinary does not waive the required gates. Resolve any material
ambiguity in procedure applicability before adopting a result. Ordinary results
may be context for later governed work, but are not activated semantic artifacts
until the designated owner completes the required artifact through the bound
legacy return or selected assigned-file transport and the existing source,
version, boundary and finalization checks pass.
