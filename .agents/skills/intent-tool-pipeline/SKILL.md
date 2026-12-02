---
name: intent-tool-pipeline
description: Review a user's intent for a new or revised local tool. Use when Root needs to decide whether build-tool-pipeline can begin contract authoring or a user decision is still needed.
---

# Review intent before build intake

Root reviews the request in the user's own words. Read the relevant conversation,
supplied materials and repository evidence before asking for clarification.
Use the following questions to assess the intent. The user can describe the
request in any format.

1. **Purpose.** What task does the user want the tool to accomplish? Determine
   whether the user has requested a build or is exploring an idea.
2. **Target.** Is this a new tool or a change to an existing one? For a change,
   identify the tool, the version the user means and the requested change.
3. **Core behavior.** Describe one representative use. What does the user supply
   or do, and what result should the tool produce?
4. **Scope and constraints.** Identify the required behavior, explicit limits
   and existing behavior the change must preserve.
5. **Success criteria.** For the representative use, what observable result would
   count as success? For example, a deduplication request needs enough context
   to tell which records count as duplicates.
6. **Remaining decisions.** Compare plausible interpretations. If they would
   change the result or scope, use prior decisions and supplied evidence to
   resolve the difference. Identify any material choice reserved for the user.

## Report the decision

- **Ready to start.** Summarize the intended outcome and the observable result
  that supports this judgment. If the user authorized delivery, pass the
  original request, relevant sources and decisions to
  [build-tool-pipeline](../build-tool-pipeline/SKILL.md) for intake with
  `handoff.next_stage: contract`. For a review-only request, return the judgment.
- **Clarification needed.** Name the unresolved choice, explain how the answer
  changes the tool, and ask the smallest question that resolves it. Reassess
  the affected items when the user answers.

Leave implementation choices within Root's authority, detailed test design and
contract wording to the build workflow. The Contractor owns contract readiness.
