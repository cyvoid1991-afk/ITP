# Bound workflow assignment entry

For control `1.2`, load the exact assignment before judging or writing.
Use this entry for Contractor, product Verifier and threshold process review.

Root supplies the task, authorized decisions, project root, run directory,
role, invocation and baseline SHA-256. Run the installed control CLI from
the repository root with the declared Python environment.

```sh
.venv/bin/python tools/intent-tool-pipeline/pipeline_ops.py --project-root "<project-root>" \
  --format json load-role-assignment --view role --run-dir "<run-directory>" \
  --role "<role>" --invocation-ref "<invocation>" --baseline-sha256 "<sha256>"
```

On Windows, use PowerShell.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
.\.venv\Scripts\python.exe tools/intent-tool-pipeline/pipeline_ops.py --project-root <project-root> --format json load-role-assignment --view role --run-dir <run-directory> --role <role> --invocation-ref <invocation> --baseline-sha256 <sha256>
```

Read the procedures returned for your assignment and the actual authorized inputs.
For product work, the procedures include the complete shared role instructions,
role skill, adapter and output template. For threshold review, read the complete
Verifier role instructions and follow the adapter's threshold review section.
Use the assignment, input identities, exact `output_path` and `permitted_outputs`
from the response. On a dispatch-bound run, `dispatch` identifies the recorded
executor and host agent. Both executor types follow the same semantic procedure.

The role view is the normal reading path. If you need a specific additional
rule, look it up in its governing reference. The default `full` view remains
available for audit and compatibility. Missing or stale bindings block the
assignment. Loading alone establishes neither reading nor semantic readiness.

Copy `required_result_binding` unchanged into the result. Use one top-level
`procedure_binding` mapping in contract YAML or threshold review JSON. Use exactly
one `<!-- procedure-binding: {JSON} -->` comment in the Markdown product report.

Write the exact assigned file and any product Verifier probes explicitly
permitted by the assignment. Keep all work within the assigned boundary and
complete it directly. Return the path, artifact/version where applicable,
invocation, final SHA-256, judgment, inputs read, unresolved conditions and
evidence references. Root registers the exact submission bytes for product
work and finishes the audit for threshold process review. Any additional
rounds require an independent review and an actual affirmative user response.
