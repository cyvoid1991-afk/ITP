# Procedure binding for control 1.2

Control `1.2` binds the required procedures, original inputs and exact output
to each semantic assignment and its result. New runs use `1.2` by default.
See the [artifact protocol](agent-artifact-protocol.md) and
[run setup and recovery procedure](agent-rollout.md).

## Assignment and loading

The control package's fixed registry derives the step, role and required
procedures from the artifact or threshold-review assignment. Root cannot replace
the mandatory list. Trusted `agents` and `tool` namespaces resolve only allowlisted
assets from the installed framework and its repository/bundle `.agents` tree.
The product project root still bounds ordinary input references. The registry
uses the governed role to select procedures for both registered and
general-purpose executors. A read-only explorer uses the start/finish audit
without a semantic artifact or submission.

`role-boundary start` retains `procedure_binding` in the existing baseline,
including mandatory asset identities and original bytes. The baseline hash binds
the run, role, invocation, procedures, inputs and exact output assignment together.
The child reads the stable
[assignment entry](../../../../.agents/skills/build-tool-pipeline/references/assignment-entry.md)
and invokes `load-role-assignment` with the run, role, invocation and baseline
digest. For normal dispatch, pass `--view role`. The loader validates all bound
assets and current inputs before returning either view.

| View | Procedure bodies |
| --- | --- |
| `role`, Contractor or product Verifier | Complete shared role instructions, role skill, governing adapter and exact output template |
| `role`, threshold process review | Complete Verifier role instructions and the verification adapter. Follow its threshold review section. |
| `full` (default) | All registry-bound bodies and retained byte snapshots for audit and compatibility |

Both views return the result binding, assigned inputs and write scope. The role
view identifies and hashes each returned procedure. The result binding covers
the complete snapshot, including assets only visible in the full view. The baseline retains
the same complete original bytes, and `required_result_binding` is identical
in both views. Loading is read-only. The child reads the actual authorized
inputs and judges them independently. The only permitted writes are the assigned
result and any explicitly allowed product Verifier probes.

## Dispatch evidence

For new `1.2` runs, `initialize_run.py --dispatch-root-id
<host-root-id>` opts into dispatch binding for Contractor, product Verifier and
threshold process review. Root checks host identity and type for each executor
under the [dispatch procedure](../../../../.agents/skills/build-tool-pipeline/references/invocation.md#select-semantic-executors).
The Root-controlled host envelope supplied through `--dispatch-ref` binds
`run_id`, `role`, `executor_type`, `agent_id` and `invocation_ref` to the
existing inputs, procedures, output and baseline. The loader returns the bound
executor and the usual result binding. The child's report or claim of identity
cannot replace the host evidence.

Root records implementation, integration and repair participants through
`record-participant` before work. Contractor and Verifier use distinct agent
instances. The assignment rejects Verifier reuse by a participant or Root.
At finalization or threshold boundary finish, `--return-ref` supplies the
same identity fields and the submitted `content_sha256`, which Root captures
from the host-routed return. A product verification receipt also binds the
exact registered contract and candidate archive digests. An eligible host
identity, matching return, current candidate and clean write boundary are
required for admission. Trust in the host and the Root process that records
dispatch evidence is a prerequisite.

Runs initialized without dispatch binding use the ordinary assignment and
receipt procedure.

## Result and admission

Copy the loader's `required_result_binding` exactly into the single assigned file:

```json
{"control_revision":"1.2","assignment_sha256":"<baseline SHA-256>","procedure_sha256":"<binding SHA-256>"}
```

- Product contract YAML: one top-level `procedure_binding` mapping.
- Verification report Markdown: one `<!-- procedure-binding: {JSON} -->` comment.
- Threshold review JSON: one top-level `procedure_binding` mapping.

This is transport metadata, not another semantic contract. Duplicate structured
keys or comments, missing/unsupported/mismatched binding, stale procedures or
inputs, aliases and unauthorized output reject admission. Existing readiness,
candidate identity, boundary and gate checks remain mandatory. Producer claims
cannot replace the bound assignment. Raw-spawn results have exactly the same
admission requirements; this does not prevent raw spawning on the host.

Root registers unchanged bytes and the receipt retains the binding. Consumers
read actual registered artifacts. State validation checks retained provenance;
forward mutations also require current procedures for consumed artifacts. When
procedures change, issue a fresh assignment and register its result.
Retain the complete compatible installation and original procedure assets before
updating procedure bytes; use its reader/recovery against the original project
and run paths to resolve interrupted work before new binding and forward use.
Matching committed replay checks retained bytes and returns the old receipt even
if current procedures changed. The current active version stays in place. Uncommitted
admission requires current procedures. Retain compatible readers during rollback.

## Evidence boundaries

| Evidence | What it establishes |
| --- | --- |
| Generated assignment and digests | The assigned procedure/input/output identities |
| Producer binding/acknowledgment | The producer's claim to use that assignment |
| Observed file-read/loader tool trace | Access to those bytes was observed |
| Independent verdict with relevant evidence | Bounded semantic conformance judgment |

Threshold process review remains separate from product verification. Extra
rounds require the user's explicit approval after that review.

## Recovery clarification from implementation review

Procedure currency must not prevent the operations needed to recover it. A
retained-valid modification event and repair reservation may precede fresh owner
assignments after drift. Forward consumers require current procedures for the
artifacts they consume; a superseded verdict retained during an active repair
does not stand in for the fresh verdict and must not prevent producing it.
Release and terminal product verification still require the current bound verdict.
An interrupted PREPARED registration whose installed bytes are recognized but whose
procedure is now stale follows exact-byte rollback, retaining its failed attempt;
it must not remain permanently pending or silently commit stale work.
