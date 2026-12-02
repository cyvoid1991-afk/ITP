# ITP repository working instructions

**This repository owns the public ITP seed; its runtime project root is
`tools/intent-tool-pipeline/`.** Read the [tool README](tools/intent-tool-pipeline/README.md)
and [tool instructions](tools/intent-tool-pipeline/AGENTS.md) before use or changes.
Shared skills are in `.agents/skills/` and registered project roles are in
`.codex/agents/`; preserve their authority and independent-verifier boundaries.

## Writing Quality

Apply these rules to all written output, including conversations, code comments, reports, specifications, plans, and generated documents, in both Korean and English.

- **Low cognitive load:** Write sentences that a technically competent reader can understand on the first reading, without mentally reconstructing their meaning.
- **Clear sentence structure:** Make the subject, action, and relationship between ideas explicit. Avoid ambiguous references, convoluted syntax, and excessive noun stacking.
- **Natural expression:** Use fluent, idiomatic language. Avoid translation-like phrasing, artificial formality, and awkward combinations of otherwise correct technical terms.
- **Direct meaning:** Express the intended meaning directly rather than through abstract, indirect, or unnecessarily sophisticated wording.
- **Preserve technical depth:** Maintain technical precision, information density, and established terminology. Simplify the language, not the underlying concepts.
- **Preserve structure:** Keep appropriate headings, bullet points, tables, and concise technical reporting. Do not expand concise content into lengthy prose merely to improve readability.
- **Editorial review:** Rewrite any sentence that sounds unnatural or requires rereading. Prioritize immediate comprehension over linguistic sophistication.

## Work and ownership

| Work | Location |
| --- | --- |
| Framework runtime, procedures and tests | `tools/intent-tool-pipeline/` |
| New pipeline product source | Tool-local `codex_workspace/<tool_name>/` |
| Supplied intent | Tool-local `intent_deliver/` |
| Run evidence and framework records | Tool-local `workspace/` |
| Governed release archives | Tool-local `deliverables/` |
| Disposable reproducible work | Root `.tmp/` or tool-local `test_workspace/t/` |

Inspect the working tree and applicable local instructions first; preserve
unrelated changes. Prefer small reversible changes. Resolve absolute paths and
authorized scope before deletion or moving. Keep source and required evidence
out of disposable directories. Use the repository-root `.venv/`; follow the
[engineering guide](docs/engineering.md) for path budgets and package checks.

ITP is optional. Framework maintenance, analysis and simple isolated fixes stay
outside governed delivery. Read the build-tool-pipeline skill and bound adapter
for governed tool delivery. Do not bypass failed deterministic gates. The
initializer defaults to control `1.2` and accepts explicit `1.1` or `1.0`.

## Delegation and evidence

Root owns decomposition, integration and final validation. Follow the
[delegation policy](.agents/delegation-policy.md) and exact role instructions.
Assign bounded scope and exclusive write ownership; tell agents they share a
workspace and must preserve others' changes. Do not concurrently write shared
state or artifacts. Keep semantic roles within their declared write boundaries
and preserve verifier independence.

Run relevant smoke checks and necessary automated tests for executable changes;
report failed/unperformed checks. Verify documented commands and paths. Use
English for repository reports, preserving source quotations/raw evidence in
their original language. Lead with conclusions and explain facts, interpretation,
impact, trade-offs and failure conditions when material.

## Revision history

Record each revision in the same change as the work it describes. Use the
component's existing changelog for component changes. Use the
[root changelog](CHANGELOG.md) for repository policy, public packaging, and
shared skills or role instructions that have no changelog of their own. Record
pipeline component changes in the [tool changelog](tools/intent-tool-pipeline/CHANGELOG.md).

Follow the destination's existing format. Include the date, revision identifier
when available, what changed and why, affected scope, compatibility impact,
checks performed, and any verification limits. Preserve historical entries,
releases, component manifests and original evidence. Add corrections as new entries.

Read [source identity](SOURCE_IDENTITY.md) before making provenance claims.
