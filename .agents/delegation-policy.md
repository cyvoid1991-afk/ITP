# Repository Delegation Policy

Read this policy before delegating repository work.

## Built-in Workers

- During authorized coding work, built-in `worker` agents may handle
  implementation, fixes, and tests when the current runtime permits delegation.
- Before dispatch, read the active harness in [role-presets.json](../role-presets.json).
  For ordinary assignments, use `worker` for implementation, `explorer` for
  read-only investigation, and `subagent` for other general assignments.
  Root chooses a host-supported model and effort pair from that role's list
  for each assignment, without requesting approval. Pass both values explicitly
  when the host supports overrides. If no listed pair is usable, report the
  affected role and ask the user before using another pair.
  A general-purpose executor assigned as Contractor or Verifier uses that
  semantic role's preset instead.
- When model overrides require partial or no history, use `fork_turns="none"`
  and provide context, inputs, expected outputs, and exclusive file ownership.
  Explain that the workspace is shared and other changes must be preserved.
- Built-in workers and explorers follow the current runtime's delegation
  authority. Codex project defaults are in [.codex/config.toml](../.codex/config.toml).
  The host determines which permissions and limits it enforces.

## Governed Implementation

After contract readiness and before product edits, inspect the active contract,
implementation scope and live agent inventory. Account for retained threads and
reserve capacity for required roles. For each worthwhile independent assignment,
agree the interface, identify the worker's exclusive files and isolated workspace,
and specify an observable integration result. Give the worker the registered contract and an implementation brief with the
relevant REQ and ACC IDs. Ask for a reviewable change with test commands and
behavioral RED/GREEN evidence for new or changed executable behavior.

Dispatch when useful work can proceed in parallel and capacity permits. Continue
the complementary Root task while the worker is active. Reuse eligible workers
where the host supports it. When a small change is coupled or capacity is
reserved for required roles, do the work directly. Record the reason in the
existing implementation notes when it explains the outcome.

Root owns shared architecture decisions, reviews and integrates accepted changes,
and runs the integrated tests before requesting implementation PASS. Keep
independent verification with the Verifier and report findings back to the
implementation team for repairs.

For each actual dispatch, report the identity returned by the host and the
observed integration result.

## Governed role assignments

The Contractor and Verifier carry out their assignments directly. Root owns
canonical run state and registers their results. Follow the
[invocation procedure](skills/build-tool-pipeline/references/invocation.md)
for executor selection, write boundaries, evidence and result submission.
For control selection or recovery of an existing run, follow the
[rollout procedure](../tools/intent-tool-pipeline/docs/contracts/agent-rollout.md).
