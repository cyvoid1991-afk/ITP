# Repository Delegation Policy

Read this policy before delegating repository work. It preserves the execution
limits formerly recorded in root [AGENTS.md](../AGENTS.md) and describes how
Root may assign bounded implementation work during authorized Workflow B.

## Built-in Workers

- During authorized coding work, built-in `worker` agents may handle
  implementation, fixes, and tests when the current runtime permits delegation.
- Explicitly select `gpt-6.2-sol` with `medium` or `high`
  reasoning. Other worker settings require user authorization. Semantic-role
  executor selection follows its own instructions.
- When model overrides require partial or no history, use `fork_turns="none"`
  and provide context, inputs, expected outputs, and exclusive file ownership.
  Explain that the workspace is shared and other changes must be preserved.
- Built-in workers and explorers follow the current runtime's delegation
  authority. This document does not override runtime restrictions.

## Workflow B Implementation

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

### Delegation walkthrough

- **Independent work with capacity.** The contract requires an empty input
  diagnostic and exit code 2. Agree that the parser raises `EmptyInputError`.
  Assign `parser.py` and `test_parser.py` exclusively to a worker in an isolated
  checkout. While it implements the parser and its unit test, Root implements
  the exception handling in `cli.py` and the CLI integration test. Root integrates
  the change and checks that an empty file produces `Input is empty` on stderr
  and exits with code 2.
- **Coupled work or constrained capacity.** When a one-file fix changes how an
  existing command formats the empty-input diagnostic, Root edits the command
  and runs its existing test. The edit and test share the same behavior and the
  remaining slot is reserved for Verifier, so the implementation notes record
  why Root handled the change directly.

These are procedure examples. Report an actual dispatch with the host's returned
identity and the observed integration result.

## Role and Workflow Boundaries

- Before assigning a custom role, read its configuration under
  [.codex/agents/](../.codex/agents/) and its applicable task instructions.
  Preserve its read-only or isolated-probe write boundary and delegation limits.
- The current custom roles `product_intake_consultant`,
  `product_contract_agent`, `independent_verifier`, `theoretical_analysis_agent`,
  and `collaborative_intent_shaping_agent`
  must not spawn subagents.
  Their role configurations retain those prohibitions.
- A general-purpose agent holding the governed Workflow B Contractor or
  Verifier assignment must complete it directly. Use the
  [Workflow B dispatch procedure](skills/build-tool-pipeline/references/invocation.md#select-workflow-b-executors)
  to select eligible instances and retain host evidence.
- Reserve capacity for required roles. Keep concurrent writes on disjoint
  files and leave canonical run state and semantic registration to Root.
- Preserve verifier independence. Role selection alone does not invoke ITP;
  governed ITP assignments follow the
  [ITP instructions](../tools/intent-tool-pipeline/AGENTS.md).

## Task-scoped artifact output

Role selection never grants ambient write permission or selects a pipeline.
Preserve reusable semantic reasoning; bind procedure-specific paths, schemas,
commands and lifecycle rules outside it. Contractor and Verifier may author an exact new noncanonical result only
under the task's explicit procedure exception. Ordinary Contractor calls stay
read-only and Verifier evidence stays isolated.
Parent-inherited runtime permissions are separate from this authorized write scope.
Root retains canonical registration and state ownership.

For ITP, use the selected/legacy branches in the
[invocation procedure](skills/build-tool-pipeline/references/invocation.md).
Revision `ITP-20261101-DEFAULT12` (2026-11-01), authorized by the user after S7,
makes control `1.2` the new-run default. Explicit `1.1` remains compatible;
legacy `1.0` requires explicit `--control-revision 1.0` for a new run. Follow the
[rollout procedure](../tools/intent-tool-pipeline/docs/contracts/agent-rollout.md)
for selection, procedure drift and compatible recovery. Check effective role
reload; do not claim permission support from static configuration. Existing runs
retain their selectors, evidence and round history.

## Configuration Defaults

[.codex/config.toml](../.codex/config.toml) supplies project defaults. Those
defaults neither replace the worker limits above nor guarantee a
runtime-enforced ceiling. Custom-role model and reasoning settings remain
in their role configurations.
