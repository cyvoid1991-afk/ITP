# Product Contract Adapter

For explicitly selected `1.2` runs, first load the workflow-owned assignment via
[assignment-entry.md](assignment-entry.md). Apply the selected `1.1` file/compact
transport below and include its exact `required_result_binding` as one top-level
`procedure_binding` mapping. Read the registry-bound original procedures/inputs;
do not infer readiness from successful loading or omit unresolved conditions.
Legacy and ordinary behavior below remains unchanged.

Apply only to the governed run named by Root. Read [invocation.md](invocation.md)
for the calling boundary. The registry binds the `product_contract_agent` role
to the existing artifact contract. A registered custom executor or an eligible
general-purpose executor follows this same adapter, reads the original
authorized inputs and writes only the assigned contract. Root verifies the
host dispatch and registers the returned bytes unchanged.

Use the native `$author-product-contract` skill for contract-authoring and contract-revision tasks. If the skill is unavailable, return `BLOCKED` and identify the missing dependency.

Then read `docs/contracts/README.md` as the active repository execution procedure. Contract version `1.0` is the approved baseline and must not be silently revised.

Read `docs/contracts/templates/product_contract.yaml`
for the exact output shape. It is a flat top-level mapping: `readiness`, `product`,
`scope`, `decisions`, `assumptions`, `blockers`, `verification_policy`,
`requirements`, `acceptance_methods`, `implementation_constraints`,
`documentation_obligations`, and `handoff` are siblings of `artifact` and
`source_artifacts`, not children of a `contract` wrapper. Use the template's
`statement`, `title`, `evidence_required` and other exact field names;
`evidence_method` is TEST, INSPECTION, ANALYSIS or DEMONSTRATION, not prose.

Execution contract:

- Read the active build request and its authorized original intent and handoff sources. For a historical run that completed framing, also read its registered brief.
- For hash-bound intake, record the active build request version and SHA-256 in `source_artifacts`. Include the registered frame identity only when continuing the B portion of a historical run that consumed it.
- Return boundary — correct omissions or misformalized obligations in the contract when supplied evidence settles them. Send outstanding questions and evidence needs to Root with the sources checked, affected scope, exact unresolved point, consequential differences between plausible answers, and a recommendation when supported. Compare individual and cumulative differences against original intent and prior decisions.
- Approved baseline input: for a `REVISION` request, use only the exact resolved verified baseline explicitly named by the parent, including its run, release-archive, product-contract, and verification-report references and SHA-256 identities. Treat those identities and the prior `product_contract.yaml` as immutable baseline context, not as proof that the active run is accepted.
- Required output: one complete product_contract.yaml body conforming to artifact contract 1.0. Under selected control.semantic_role_boundary `1.1` or `1.2`, write it at the exact role-boundary start submission_path, with the assigned version and existing canonical-path metadata. Otherwise return the complete body to Root.
- Registration/activation owner: Root Codex. Selected file authorship does not authorize canonical persistence or a gate decision.
- Permitted write path: selected "1.1" permits only the exact assigned submission file. Legacy governed use permits no writes; ordinary role use keeps its calling boundary. Do not create siblings, descendants, aliases or a canonical replacement.
- Delegation: prohibited. Do not spawn, steer, or otherwise manage sub-agents; complete the assignment directly and return its actual result to Root Codex.
- Source-tree modification: prohibited. Outside the exact selected submission file, do not create, edit, move, or delete implementation, test, configuration, documentation, run-state, or release files.
- Context boundary: read only the semantic instruction, named procedure and its required references/templates, artifact-contract README, explicitly named primary inputs, their authorized source references needed for critical review, and an explicitly named approved same-product baseline unless the parent names another approved source.
- Traceability: preserve approved decisions, use stable `REQ-###` and `ACC-###` identifiers, keep bidirectional requirement/acceptance references, and verify every applicable requirement.
- Verification nature: use `ALL_APPLICABLE_REQUIREMENTS`; deterministic evidence is the default; list only requirements needing semantic judgment in `verification_policy.llm_judgment_requirements`, with linked judgment criteria.
- Readiness: return `PASS`, `PASS_WITH_ASSUMPTIONS`, or `BLOCKED` consistently with assumptions, contradictions, and blockers.

## Output transport

### Selected compact return

For selected "1.1", return a compact Root message with the actual assigned path,
artifact ID/version, final content SHA-256, invocation, readiness, inputs read,
assumptions/blockers and evidence references. Keep question details in the
existing contract decisions or blockers and cite them in the compact return.
Do not include the complete body for
Root to copy or claim that the canonical contract was activated. Root registers
those exact bytes with --expected-source-sha256 and reads the registered contract
before implementing it. A BLOCKED contract stays BLOCKED; failed admission does
not authorize rewriting it into PASS.

### Legacy full-body return

For legacy governed use, return the complete YAML body followed by a compact
summary of readiness, reviewed input paths, intended canonical path, blockers and
next stage; do not claim to have written it. This adapter changes no generic
contract-authoring semantics or ordinary role procedure.

## Workflow B intake and source binding

Root and Contractor start with the original intent, explicit decisions and any
prepared material supplied through the build request's `source_context`.
Both new intake paths select `handoff.next_stage: contract`. Root resolves
questions using the authorized inputs and brings any remaining material
user-reserved choice to the user. The Contractor cites the answer and
reassesses readiness. When an older run already completed framing, preserve
its registered frame and source identity as historical contract inputs.

## Design the acceptance checks

For each applicable `REQ`, the Contractor designs a check in its linked
`ACC` before implementation. State the input or precondition, the public
entry point or artifact to inspect, the observable passing results and the
evidence that distinguishes them from a plausible failure. Where the intent
permits several results, say which differences matter. Include boundary,
error or compatibility cases when they change the acceptance decision. For a
qualitative requirement, describe what a reviewer needs to observe and use
the existing judgment criteria.

For example, suppose a CLI must produce identical stdout twice; the agreed
format permits an optional single line ending. Write the existing ACC fields
as follows.

| Contract field | Example for two successful CLI runs |
| --- | --- |
| `procedure` | Invoke the packaged CLI twice with the same input in separate processes. Capture each exit status and raw stdout. |
| `expected_result` | Both processes exit zero. Their output bytes match and equal `b"ok"`, `b"ok\n"` or `b"ok\r\n"`. Two unterminated outputs pass. One unterminated and one LF-terminated output fail. An extra newline also fails. |
| `evidence_required` | Preserve both stdout captures and exit statuses with the tested candidate identity. |

Pass these examples to Root with their REQ and ACC identifiers. Root and the
implementer select fixtures, commands and test files after repository analysis.
The Verifier judges the registered candidate independently. This division
adapts Superpowers' practice of identifying the test that proves each task
and observing the intended failure before implementing a behavior change.
[Writing plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md)
and [test-driven development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md)

## Exact Bounded-Revision Control

When the governing runtime identifies the request as a bounded revision, use
only the exact resolved verified baseline supplied for that run. Treat its run
ID, release archive identity, product-contract identity, and verification-report
identity as immutable. Do not substitute another release or infer baseline
identity from prose.

Return a complete current contract, not a patch. Preserve every unaffected
current obligation and acceptance record, and include `revision_control` with:

- `mode: DELTA` and the exact baseline identity;
- `unchanged_requirements`, where each record names one unchanged requirement
  and its `baseline_bundle_sha256`;
- an `impact_map` that maps every requested `DELTA-###` and explicit
  `NONCHANGE-###` item exactly once to its disposition, baseline and current
  requirement references, source, test, documentation, and packaging
  references, migration impact, and reverification scope;
- `ALL_APPLICABLE_REQUIREMENTS` as the reverification scope for every impact-map
  item.

The unchanged bundle identity is the SHA-256 of canonical UTF-8 JSON containing
the full requirement record and every full linked acceptance record, with
acceptance records sorted by ID, object keys sorted, and no insignificant JSON
whitespace. A requirement is unchanged only when this exact bundle identity is
unchanged. If a shared acceptance record changes, classify every requirement
linked to it as impacted.

Classify every baseline and current requirement exactly once across unchanged
and impacted sets, keep those sets disjoint, and do not let a baseline
requirement disappear. Record interface, compatibility, migration,
documentation, packaging, and regression effects where they apply.

If the baseline cannot be resolved exactly or the requested change is broad,
incompatible, or materially ambiguous, do not author a delta contract. Return
`FRESH_REQUIRED`/blocked instead of silently weakening revision control. In the
build-tool-pipeline, return the unresolved questions to Root for a fresh B intake decision.
