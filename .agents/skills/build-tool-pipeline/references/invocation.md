# Semantic role invocation

## Procedure binding for control 1.2

Control `1.2` is the default for new runs. Root supplies the task, authorized
decisions and exact assignment identity. The agent follows the
[assignment entry](assignment-entry.md), runs `load-role-assignment --view role`
and reads the returned procedures and actual inputs. Both executor types use
this role view. The default `full` view is available for audit and compatibility.
Missing or stale binding blocks registration and forward use. Preserve the
recorded control revision on resume. See the
[binding contract](../../../../tools/intent-tool-pipeline/docs/contracts/procedure-binding.md)
for admission, drift and replay.

## Select the assignment

| Assignment | Governed role | Semantic procedure |
| --- | --- | --- |
| Contract | `product_contract_agent` | [author-product-contract](../../author-product-contract/SKILL.md) and [contract-adapter.md](contract-adapter.md) |
| Verification or revalidation | `independent_verifier` | [independent-verification](../../independent-verification/SKILL.md) and [verification-adapter.md](verification-adapter.md) |
| Threshold process review | `independent_verifier` | [Threshold review section](verification-adapter.md#selected-threshold-process-review) |

Root names the assignment and expected judgment in each invocation or follow-up.
The control `1.2` role view supplies the complete shared role instructions and
the applicable adapter. Product assignments also receive their role skill and
exact artifact template. Threshold reviewers apply only the threshold section
of the adapter. For `1.0` or `1.1`, use the selected skill and the adapter's
legacy or exact-file instructions.

## Select semantic executors

Before initializing a run, inspect the host's callable types and live thread
capacity. Root selects each role independently. Use the registered
`product_contract_agent` or `independent_verifier` type when callable. The
registered Contractor uses `gpt-6.3-astra` with `high` reasoning. The
registered Verifier uses `gpt-6.3-astra` with `medium` reasoning.
If either registered type is unavailable, Root may use the host's
`general-purpose` type for that role on a dispatch-bound run. Use the role's selected settings at dispatch.

Read [role-presets.json](../../../../role-presets.json) at each assignment,
including reuse and revalidation. Select the active harness key and the
`contractor` or `verifier` entry. Require a nonempty model and effort. If the
file or selection is missing or invalid, identify the affected key and ask
for a correction. Apply a valid preset directly. An explicit request for this
run overrides only the named settings. Record the override in the run decisions.
Map the two values to the host's supported controls.

For either Codex fallback, explicitly pass the selected `model`,
`reasoning_effort` and `fork_turns="none"` when spawning. Supply the assignment
context explicitly. For a registered role, use its configuration or a supported
host override. If the host cannot apply the selection, explain the limitation
and ask before substituting settings. Reuse an eligible instance only if its
settings match. Apply later changes to future assignments, including revalidation
and threshold reviews. Preserve prior dispatch records.

In the existing run notes, record the host identity, requested model and effort,
and any effective values the host confirms. Mark unobservable values unverified.
Budget for two distinct host agent identities even if the roles run
sequentially. Confirm assigned-file capability before dispatch.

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

For a new control `1.2` run, pass
`--dispatch-root-id <host-root-agent-or-thread-id>` to `initialize_run.py` to
select dispatch binding. It governs both executor types. A fallback executor requires a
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

For each dispatch-bound assignment, Root follows this order:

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
   Give the assignment only to the identified agent. Require it to use
   [assignment-entry.md](assignment-entry.md) with `--view role`, read the returned
   procedures and authorized original inputs, and keep writes to the assigned
   result and any permitted isolated probes.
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

For example, from `tools/intent-tool-pipeline/` on POSIX, initialize a run
after checking capacity. The request uses `handoff.next_stage: contract`:

```sh
../../.venv/bin/python ../../.agents/skills/build-tool-pipeline/scripts/initialize_run.py \
  --format json --request "<request>" --dispatch-root-id "<host-root-id>"
```

Capture the waiting Contractor's dispatch and start its assignment.

```sh
../../.venv/bin/python pipeline_ops.py --format json role-boundary start \
  --run-dir "<run>" --role product_contract_agent --invocation-ref "<invocation>" \
  --artifact product_contract --dispatch-ref "<dispatch-json>"
```

The Contractor loads its role view, reads the actual inputs and completes the
assigned file.

```sh
../../.venv/bin/python pipeline_ops.py --format json load-role-assignment --view role \
  --run-dir "<run>" --role product_contract_agent --invocation-ref "<invocation>" \
  --baseline-sha256 "<start-baseline-sha256>"
```

Root finalizes after the host-routed return.

```sh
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
and round-recovery clarification for Root's transport and recovery operations.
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
registered contract or report; downstream consumers read the registered body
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

Root uses the [role boundary](gate-map.md#semantic-invocation-boundary) and the
[current stage](gate-map.md#stage-command-map) for registration and advancement. The agent owns its semantic return; Root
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
