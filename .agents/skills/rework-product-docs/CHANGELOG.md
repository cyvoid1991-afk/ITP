# Rework Product Documentation history

## 2026-12-01 — DOCS-20261201-READING-PATHS — Shorter, task-focused documentation

- Make reading paths and compression the focus. Replace the fixed layout
  with five steps that diagnose, regroup, and verify documentation around
  representative tasks. Keep a single guide when it provides a complete path.
- Use applicable host instructions when present. Remove pipeline procedures
  from the skill. Use code and existing tests for targeted fact checks and flag
  unresolved claims on the affected path.
- Revise the maintained SKILL, references, and UI metadata. The invocation
  name and reference paths are retained for existing callers.
- Author review checked YAML metadata, local links, whitespace, and synthetic
  paths for fresh calculation, saved-result rendering, and compact inspection.
  The task paths kept the required setup, compatibility, commands, units, and
  result checks accessible. The SKILL went from 159 to 55 lines, and the SKILL
  plus references went from 610 to 142 lines.
- The walkthrough used hypothetical commands and inspected them as text. Live
  host loading and independent reader performance were outside this review.
- Follow-up: clarify when to inspect linked code and run a safe focused check
  so a shorter guide preserves its executable path. A moved fixture guide
  resolved its code link and its command returned the documented default.
  Metadata, links, and whitespace checks passed. The entry is now 59 lines.
- Add a pre-edit task baseline and repeat the documented action when its
  reading path changes. Check direct entry, output meaning, warnings, and side
  effects before comparing full-file or section reading effort.
- A synthetic renderer caught missing prerequisites after a guide move with
  identical command text. After repair, the normal entry, existing direct
  link, and moved guide produced the expected output and warning and preserved
  the saved input. For the normal entry, whitespace-separated words across
  loaded documentation files fell from 101 to 37 in this fixture.
- Keep current docs active until a separately staged draft passes the required
  checks. Preserve exact starting files for comparison and restoration, using
  file copies without version control. Retain the copy through the final
  installed-path check.
- A non-Git fixture kept its active files during a failed draft check,
  restored the original bytes after an incomplete install, and passed the
  installed-path check after a complete replacement.
- Compared with main at `2314067`, the entry is 69 lines (previously 159) and
  the entry plus references is 166 lines (previously 610). YAML, reference
  links, and whitespace checks passed. The fixtures were author-run.
  Comparative live agent performance and context consumption remain unmeasured.

## 2026-11-18 — DOCS-20261118-LAYOUT — Default product documentation layout

- Trigger: the user requested repeated selection of the document roles observed
  in Jitter Management: AGENTS.md, SKILL.md, README.md and detailed guides in docs/.
- Default authorized rework to those roles; distinguish product paths from
  pipeline paths. Explain explicit layout, host/distribution, compact-content or
  edit-scope exceptions without repeatedly asking for an established preference.
- Preserve AGENTS authority, existing discovery paths, supported behavior and
  historical evidence. Document task-specific prerequisites, direct guide entry,
  portable relative paths, current/history separation and affected example/package
  consumers. Accurate content may still need relocation to the selected layout.
- Scope: skill instructions, design/review/examples, UI metadata, repository
  preference and the explicit distribution inventory. Existing products, role
  configuration, runtime code, release archives and original manifests are not
  revised or migrated by this change.

### Verification

- Author-applied isolated scenarios: normal rework with stored-result rendering,
  conflicting documented/implemented units, partial evidence, an explicit compact
  layout and restricted AGENTS edit scope. Reviewed actual edits/holds; protected
  source, stored results, compact documents and out-of-scope AGENTS stayed intact.
- A copied synthetic product resolved its local routes and executed the documented
  rendering recipe against an existing result, producing `2.0 ms` without a new
  calculation. This is fixture execution, not JM runtime or host-discovery proof.
- Skill metadata parsed, local file links and diff whitespace checked. The
  distribution suite reported 44 passed, 2 host-dependent skips and 2 failures.
  Both failures concern repository-wide document publication closure; the full
  24-line diagnostic matches unmodified main exactly. No new dangling bundle
  references were introduced.
- Limits: author review, not independent evaluation. No fresh operator benchmark,
  measured reading-cost improvement, actual host reload, product migration or
  full framework/product suite was performed. Existing distribution failures
  remain outside this documentation revision.
