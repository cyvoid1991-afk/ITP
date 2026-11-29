# Workflow procedure binding (selected control 1.2)

**Control `1.2` binds workflow-owned procedures to an invocation and its result.
It is the new-run initialization default; explicit `1.1` remains compatible and
new legacy `1.0` requires explicit selection.**

Current override: `ITP-20261101-DEFAULT12`, 2026-11-01, user-authorized after S7.
The default change applies only to new runs; prior selectors and evidence stay
unchanged. S7 activation: `ITP-20261101-ARTIFACT-S7`, 2026-11-01; new-run guidance
is published in the [operating and recovery procedure](agent-rollout.md).
Design identity: `ITP-20261030-ARTIFACT-S5`, 2026-10-30. The original isolated-trial
status is retained as design provenance; it is superseded by this S7 annotation.
This supplements the
[1.1 artifact protocol](agent-artifact-protocol.md) and preserves its ownership,
round, receipt and recovery rules. Explicit `1.1` remains compatible; ordinary
unbound roles, configured models/reasoning and role boundaries stay unchanged.
No migration, release or additional-round permission follows. It does not redefine
old receipts. The retained design is
[S5 design](../../workspace/framework_development/aa-impl/s5-design.md).

## Assignment and loading

The control package's fixed registry derives the workflow, step, role and required
procedures from the artifact or threshold-review assignment. Root cannot replace
the mandatory list. Trusted `agents` and `tool` namespaces resolve only allowlisted
assets from the installed framework and its repository/bundle `.agents` tree.
The product project root still bounds ordinary input references. The registry
uses governed roles for procedure selection. On dispatch-bound Workflow B this
selection applies to both the registered custom and general-purpose executor.
Registry `ITP-20261129-SHARED-ROLE-INSTRUCTIONS` includes the complete Contractor
or Verifier instructions in the bound assets. Threshold reviewers receive the
Verifier instructions. The loader returns their original text and digest.
Archived assignments and receipts under `ITP-20261030-ARTIFACT-S5-D1` validate
against their recorded asset list. Issue a fresh assignment for work that
requires current instructions.
A read-only explorer uses the existing start/finish audit with no semantic
artifact, procedure assignment or submission grant. Workflow A bindings are
retained for historical validation. A valid completed frame can serve as fixed
input for a new Workflow B assignment on the existing run.

`role-boundary start` retains `procedure_binding` in the existing baseline,
including mandatory asset identities and original bytes. The baseline hash binds
the run, role, invocation, procedures, inputs and exact output assignment together.
The child reads the stable
[assignment entry](../../../../.agents/skills/build-tool-pipeline/references/assignment-entry.md)
and invokes `load-role-assignment` with the run, role, invocation and baseline
digest. Loading is read-only; the child must then read original inputs and perform
its own semantic judgment. No child sidecar or control-state write is authorized.

## Workflow B dispatch evidence

For new direct or prepared `1.2` runs, `initialize_run.py --dispatch-root-id
<host-root-id>` opts into dispatch binding for Contractor, product Verifier and
threshold process review. Root checks host identity and type for each executor
under the [dispatch procedure](../../../../.agents/skills/build-tool-pipeline/references/invocation.md#select-workflow-b-executors).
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

Use the recorded path for runs without the opt-in. Their existing assignments
and receipts retain their recorded semantics and can be validated or recovered
using compatible procedures.

## Result and admission

Copy the loader's `required_result_binding` exactly into the single assigned file:

```json
{"control_revision":"1.2","assignment_sha256":"<baseline SHA-256>","procedure_sha256":"<binding SHA-256>"}
```

- Product contract YAML: one top-level `procedure_binding` mapping.
- Verification report Markdown: one `<!-- procedure-binding: {JSON} -->` comment. Historical framing briefs retain the same binding format.
- Threshold review JSON: one top-level `procedure_binding` mapping.

This is transport metadata, not another semantic contract. Duplicate structured
keys or comments, missing/unsupported/mismatched binding, stale procedures or
inputs, aliases and unauthorized output reject admission. Existing readiness,
candidate identity, boundary and gate checks remain mandatory. Producer claims
cannot replace the bound assignment. Raw-spawn results have exactly the same
admission requirements; this does not prevent raw spawning on the host.

Root registers unchanged bytes and the receipt retains the binding. Consumers
read actual registered artifacts. State validation checks retained provenance;
forward Workflow B mutations also require current procedures for B-owned artifacts.
When those procedures change, issue a fresh B assignment and register its result.
Continue to validate the completed frame against its retained binding.
Retain the complete compatible installation and original procedure assets before
updating procedure bytes; use its reader/recovery against the original project
and run paths to resolve interrupted work before new binding and forward use.
Matching committed replay checks retained bytes and returns the old receipt even
if current procedures changed; it never reactivates historical work. Uncommitted
admission requires current procedures. Retain compatible readers during rollback.

## Evidence boundaries

| Evidence | What it establishes |
| --- | --- |
| Generated assignment and digests | The assigned procedure/input/output identities |
| Producer binding/acknowledgment | The producer's claim to use that assignment |
| Observed file-read/loader tool trace | Access to those bytes was observed |
| Independent verdict with relevant evidence | Bounded semantic conformance judgment |

None proves universal comprehension or adversarial isolation. Threshold process
review remains separate from product verification and still needs actual user
approval before real additional rounds. Test-only approval fixtures are not user
authorization. S5 actual-role evidence and S6 distribution evidence remain
source-bound historical results; S7 publication does not rewrite or extend them.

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
