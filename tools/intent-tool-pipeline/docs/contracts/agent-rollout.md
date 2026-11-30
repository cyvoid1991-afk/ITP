# Run setup and recovery

Use this procedure to initialize a run, register semantic work and recover
an interrupted registration. Supply the original run paths and preserve
recorded selectors, receipts and round history.

## Selection and identities

| Run selector | Supported route | Preserved state |
| --- | --- | --- |
| `control.semantic_role_boundary: "1.0"` | Explicit complete-body return and Root finalization | Two repair attempts |
| `"1.1"` | Exact specialist submission, digest-bound finalization and receipt recovery | Root-owned four-round ledger and immutable receipts |
| `"1.2"` | New-run default; `1.1` rules plus registry-owned assignment loading/result binding | Original procedure bytes, digests and bound receipts |
| Unknown/unsupported or inconsistent metadata | Stop and select a compatible installation | No inferred version, marker removal or downgrade |

Initializer JSON reports `operational_status: PROCEDURE_BOUND` for `1.2`,
`ARTIFACT_SUBMISSION` for `1.1`, and `LEGACY` for `1.0`. These identify the selected
transport; they do not assert semantic readiness, release or round approval.

Run state uses schema `1.1`. Semantic artifacts use schema `1.0`. The initializer
refuses an existing project directory. `--run-id` sets run identity metadata.
The directory is `workspace/build_runs/<project-id>`, so use a short project ID.

The following PowerShell examples run from the repository root with the declared
`.venv`. Replace bracketed placeholders with recorded values; these are command
templates, not a script that allocates a run automatically.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
$py = (Resolve-Path .\.venv\Scripts\python.exe).Path
$ops = (Resolve-Path tools/intent-tool-pipeline/pipeline_ops.py).Path
$init = (Resolve-Path .agents/skills/build-tool-pipeline/scripts/initialize_run.py).Path
$project = '<absolute-project-root>'
$run = '<absolute-original-run-directory>'

# Default 1.2 for new procedure-bound work; stop during a freeze.
& $py $init --project-root $project --request '<project-local-request.yaml>' --format json

# Equivalent explicit selection for new procedure-bound work.
& $py $init --project-root $project --request '<project-local-request.yaml>' --control-revision 1.2 --format json

# Explicit complete-body transport.
& $py $init --project-root $project --request '<project-local-request.yaml>' --control-revision 1.0 --format json

# Explicit exact-file transport.
& $py $init --project-root $project --request '<project-local-request.yaml>' --control-revision 1.1 --format json

& $py $ops --project-root $project --format json validate-run --run-dir $run
```

## Assignment, registration and round operations

Before starting, check the installed inventory, declared environment, live
callable types and effective assigned-file permissions. Start with Contractor
and set `handoff.next_stage: contract`. Include supplied handoffs and original
inputs in `source_context`.

For `1.2`, opt into dispatch binding with `--dispatch-root-id <host-root-id>`.
Follow the [semantic executor procedure](../../../../.agents/skills/build-tool-pipeline/references/invocation.md#select-semantic-executors)
for participant and host evidence. On a dispatch-bound run, add `--dispatch-ref`
to start and `--return-ref` to finalization or threshold boundary finish.

Root starts the boundary for the governed role and passes the returned
baseline digest, original project/run paths and assigned submission path to it.
Use `product_contract_agent`/`product_contract` or
`independent_verifier`/`verification_report`. The paths are
`30_execution/sub/<audit-id>/{contract.yaml,report.md}` inside the original run.
Additional local sources use repeatable `--input-ref`.

```powershell
& $py $ops --project-root $project --format json role-boundary start --run-dir $run --role product_contract_agent --invocation-ref '<invocation>' --artifact product_contract

# The child loads the role view for control 1.2, then reads the actual inputs.
& $py $ops --project-root $project --format json load-role-assignment --view role --run-dir $run --role product_contract_agent --invocation-ref '<invocation>' --baseline-sha256 '<baseline-sha256>'

# Root registers the specialist's unchanged assigned file, under both 1.1 and 1.2.
& $py $ops --project-root $project --format json finalize-semantic-return --run-dir $run --artifact product_contract --role product_contract_agent --invocation-ref '<invocation>' --baseline-sha256 '<baseline-sha256>' --source '<exact-assigned-file>' --expected-source-sha256 '<submission-sha256>'
```

Use `--view role` for normal Contractor, product Verifier and threshold
dispatch. The default `full` view remains available for audit and compatibility.
Copy `required_result_binding` exactly for a `1.2` assignment. Use one
top-level `procedure_binding` in YAML/JSON or one
`<!-- procedure-binding: {JSON} -->` comment in Markdown.
The receipt remains under `control.semantic_registrations[<audit-id>]` and the
journal under `30_execution/semantic_finalize/tx/<audit-id>.json`.
`persist-artifact` is available under control `1.0`.

The specialist returns the assigned path, version/digest, readiness and unresolved
conditions as a compact index. Root checks admission and routes the unchanged
artifact rather than transcribing it or routinely repeating specialist judgment.
Consumers read the actual registered bytes: Contractor compares original sources,
Root consumes the contract when implementing, and Verifier consumes the exact
contract, candidate and evidence. A compact return is never the artifact.

Admission is distinct from semantic readiness. Forward consumers must consume
actual registered bytes and satisfy the existing gates/current procedures.
For round entry, Root uses existing `update-bounce-back create/resolve` payloads
and `update-state --to-stage repair --failure-ref <latest-report-ref>
--evidence-ref <BB-ID>` with the normal status/rationale/next-action arguments.
The one count is `repair.active_attempt`, substantiated by `repair.rounds`.
Recovery does not reserve a new round or refund one. Four completed rounds do
not imply failure; further modification requires the existing separate review
and explicit user approval. See the
[round clarification](round-recovery-clarification.md) for the exact route.

## Freeze and side-by-side recovery

**Retain the complete compatible installation before changing bound procedure
bytes or reverting operational code.** Such a
change does not upgrade old assignments: forward use rejects stale `1.2` bindings.
Recover interrupted work through the compatible reader/recovery route below,
then obtain fresh owner assignments and replace affected artifacts before forward
use. A recovery reservation may precede those assignments under the
[binding recovery rules](procedure-binding.md). Never rewrite old procedure
snapshots, binding hashes, receipts, verdicts or round records.

**Root's freeze is a trusted operational instruction, not a runtime switch or
an enforced access-control feature.** Record its scope, timestamp, selected run
paths, in-flight invocations/transactions and retained control source identity
in the framework evidence. Stop new selected initialization, boundary assignment,
fresh registration, subject modification, round entry and threshold continuation.
Quiesce active specialist writers before inspecting or recovering a transaction.
Retain their completed exact submissions; do not reconstruct them from messages.

Keep the complete compatible repository/bundle installation side by side before
reverting an operational installation. It needs `pipeline_ops.py`, its complete
`pipeline_control` package and the installed registry's original `.agents` and
tool procedure assets, including templates and required referenced procedures.
Keep its known source identity and declared Python dependencies. A diagnostic
copy is not a new framework release. Preserve the original product project,
run, canonical/history files, baselines, state backups, submissions, journals,
receipts, evidence, candidate identities and round ledger **at their original
paths**. Do not copy a run into the compatible installation or repoint its
project root there.

Set `$ops` to the retained compatible installation's absolute CLI path and keep
`$project`/`$run` unchanged. `--project-root` is mandatory here because the CLI
otherwise defaults to its own tool directory. Use the compatible CLI for all
recovery operations against that run.

Recover only an already-issued matching request during the freeze. Read the
baseline, submission and journal/receipt to obtain the exact role, invocation,
artifact, baseline digest and source digest. Run the **same** documented
`finalize-semantic-return` command through the compatible CLI; there is no
separate recovery command. Preserve stdout, exit status and diagnostics.

| Durable outcome | Action and expected result |
| --- | --- |
| No journal and no canonical mutation | No transaction recovery exists; leave fresh admission stopped until Root explicitly resumes it |
| `PREPARED`, prior state/partially installed artifact | Matching finalization restores exact recognized prior bytes, retains the failed attempt, reports `FINALIZE_RECOVERED_ROLLBACK` and exits 1; this is a recovered rollback, not successful admission |
| `PREPARED`, intended state/artifact installed | Matching finalization validates and commits the recorded receipt; stale `1.2` procedures or failed validation instead cause recognized exact rollback |
| `COMMITTED`, including historical artifact | Matching finalization returns original receipt with `replayed: true`; `is_current: false` means a newer artifact remains active. Replay performs no reactivation or state rewrite |
| `ROLLED_BACK` | Preserve terminal attempt; no replay restoration occurs. Reissuing may start a fresh snapshotted admission attempt, so do not reissue during the freeze without an explicit scoped Root resumption |
| Unrecognized state/target, missing or altered provenance | Stop; retain conflict evidence. Do not overwrite later work, repair hashes, strip markers or guess original bytes |

Unrelated mutations reject while any `PREPARED` transaction remains. Validate the
run after recovery; a historical replay is not proof that current active inputs
or procedures are valid. Procedure drift requires fresh owner assignments after
resumption. Recover/roll back interrupted registrations with the compatible
implementation **before** operational code rollback; keep the reader/recovery
installation available for all retained selected records afterwards.

Control `1.0` retries use the complete-body procedure. When Root supplies a
digest, finalization verifies it. After a lost reply, inspect the active version
and boundary/finalization evidence before retrying. A producer correction uses
a new invocation and the next permitted version.
