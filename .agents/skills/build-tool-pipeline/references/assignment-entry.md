# Bound workflow assignment entry

**For an explicitly selected `1.2` run, load the workflow-owned assignment before
performing the assigned semantic work.** Use this entry for Contractor,
Verifier and threshold process review. Archived framing bindings record
earlier procedures.

Root supplies the task intent/authorized decisions, project root, run directory,
role, invocation and baseline SHA-256. From the repository root run the installed
control CLI with the declared repository Python environment:

```sh
.venv/bin/python tools/intent-tool-pipeline/pipeline_ops.py --project-root "<project-root>" \
  --format json load-role-assignment --run-dir "<run-directory>" --role "<role>" \
  --invocation-ref "<invocation>" --baseline-sha256 "<sha256>"
```

On Windows:

```powershell
$env:PYTHONIOENCODING = 'utf-8'
.\.venv\Scripts\python.exe tools/intent-tool-pipeline/pipeline_ops.py --project-root <project-root> --format json load-role-assignment --run-dir <run-directory> --role <role> --invocation-ref <invocation> --baseline-sha256 <sha256>
```

Read the returned mandatory procedure bodies, their required references and
templates, and the actual assigned inputs. On dispatch-bound Workflow B,
`dispatch` identifies the recorded executor type and host agent identity.
Follow the assigned semantic role regardless of the callable type. Use the exact
output path, apply the role's independent judgment and follow the bound skill's
readiness criteria. Missing or stale bindings block the assignment. Complete the
work directly under the role's prohibition on further delegation.

The loader supplies `required_result_binding`. Include it unchanged as one
top-level `procedure_binding` in contract YAML or review JSON; for brief/report
report Markdown include exactly one `<!-- procedure-binding: {JSON} -->` comment.
For dispatch-bound work, the assignment digest covers the recorded dispatch and
current inputs. Root retains the host-routed return evidence.
See [the binding contract](../../../../tools/intent-tool-pipeline/docs/contracts/procedure-binding.md).
Do not add a sibling acknowledgment file. Produce only the exact assigned semantic
file and, for product Verifier work, authorized isolated probes. Never modify
canonical artifacts, prior submissions, run state, procedure sources or product
files outside the assigned implementation role.

Return path, artifact/version, invocation, final SHA-256, semantic status,
inputs actually read, unresolved conditions and evidence references. Do not send
the complete body for Root transcription. Root registers unchanged bytes and
consumes the actual registered artifact. Format/admission success is not semantic
readiness, and a loading acknowledgment is not independently observed compliance.

For threshold process review use its separate assigned review shape and exact
output file. Do not turn it into a product verdict or approve continuation. Real
additional rounds require independent review followed by an actual user response.
