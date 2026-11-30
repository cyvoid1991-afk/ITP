# Product Contract Adapter

Apply this adapter to the governed run assigned by Root. For control `1.2`,
apply the role instructions, `$author-product-contract` skill, this adapter and
the exact `product_contract.yaml` template from the
[assignment entry](assignment-entry.md)'s role view. If a required procedure or
binding is unavailable, report the blocker to Root. Put the loader's exact
`required_result_binding` in one top-level `procedure_binding` mapping.

For controls `1.0` and `1.1`, read the role skill, template,
[invocation procedure](invocation.md) and
[artifact contract](../../../../tools/intent-tool-pipeline/docs/contracts/README.md)
for the selected transport.

## Contract content and readiness

- Read the active build request, original authorized sources, supplied handoff
  and any assigned verified baseline. Use additional source references only
  within the authorized scope. Compare the handoff and cumulative changes with
  the approved intent. Correct omissions supported by the sources and send
  outstanding questions to Root with the exact issue, affected scope, evidence
  checked and practical consequences.
- Record the active build request ID, version and SHA-256 in `source_artifacts`.
  Use the template's flat schema `1.0`, assigned artifact version and existing
  canonical-path metadata. Replace template placeholders, including timestamps
  with timezone-aware ISO 8601 values.
- Cite source references for the obligations. Keep stable `REQ-###` and
  `ACC-###` IDs with reciprocal requirement and acceptance references.
  Keep every applicable obligation in scope, including conditional obligations
  with a stated trigger. Use `ALL_APPLICABLE_REQUIREMENTS` and default to
  deterministic evidence. List only requirements that need explicit semantic
  judgment in `verification_policy.llm_judgment_requirements` and include
  `judgment_criteria` on at least one linked acceptance method.
- Keep `decisions`, `assumptions` and `blockers` as lists, including when
  empty. Record the rationale, source and impact of decisions. Use
  `APPROVED`, `AGENT_DECIDED`, `REJECTED`, `DEFERRED` or `SUPERSEDED`.
  Reserve `AGENT_DECIDED` for authorized reversible choices that preserve
  approved behavior and scope. Record each assumption's source or owner,
  impact if wrong and whether it requires user confirmation. For blockers,
  identify the affected work, authority, required resolution and `blocking`
  flag. Use issue statuses `OPEN`, `RESOLVED`, `ACCEPTED` or `DEFERRED`.
- Use `PASS` when the contract is ready, `PASS_WITH_ASSUMPTIONS` when only
  non-blocking assumptions must carry forward, or `BLOCKED` when a material
  ambiguity, contradiction or open blocker prevents reliable handoff. Record
  carried assumptions and open blockers in the handoff.

## Output transport

### Selected compact return

For controls `1.1` and `1.2`, write only the complete contract at the exact
assigned submission path. Return the actual path, artifact ID/version, final
SHA-256, invocation, readiness, inputs read, assumptions, blockers and evidence
references. Keep unresolved questions in the contract's decisions or blockers.
Root registers the exact bytes with `--expected-source-sha256` and reads the
registered contract before implementing it. Readiness remains the Contractor's
judgment. Registration and stage gates belong to Root.

### Legacy full-body return

For legacy governed use, return the complete YAML body followed by a compact
summary of readiness, reviewed input paths, intended canonical path, blockers and
next stage; do not claim to have written it. This adapter changes no generic
contract-authoring semantics or ordinary role procedure.

## Intake and source binding

Root and Contractor start with the original intent, explicit decisions and any
prepared material supplied through the build request's `source_context`.
New requests select `handoff.next_stage: contract`. Root resolves
questions using the authorized inputs and brings any remaining material
user-reserved choice to the user. The Contractor cites the answer and
reassesses readiness.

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

For a `REVISION` request, use the exact resolved verified baseline supplied
for the run. Preserve its run, release archive, product contract and verification
report identities. The active run still needs its own acceptance and verification.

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

Compute the unchanged bundle SHA-256 over a UTF-8 JSON object with the full
`requirement` record and the full linked `acceptance_methods` records. Sort
acceptance records by ID and sort object keys. Use compact JSON and write Unicode
characters directly. A requirement is unchanged only when this exact bundle
identity is unchanged. If a shared acceptance record changes, classify every
requirement linked to it as impacted.

Classify every baseline and current requirement exactly once across unchanged
and impacted sets, keep those sets disjoint, and do not let a baseline
requirement disappear. Record interface, compatibility, migration,
documentation, packaging, and regression effects where they apply.

If the baseline cannot be resolved exactly or the requested change is broad,
incompatible, or materially ambiguous, do not author a delta contract. Return
`FRESH_REQUIRED`/blocked instead of silently weakening revision control. In the
build-tool-pipeline, return the unresolved questions to Root for a fresh intake decision.
