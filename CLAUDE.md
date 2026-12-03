# ITP in Claude Code

@AGENTS.md

This checkout's Claude Code setup uses project skills in `.claude/skills/`.
Each entry opens the canonical `.agents/skills/<name>/SKILL.md`. Resolve its
references from the original file location. For pipeline work, read
`tools/intent-tool-pipeline/AGENTS.md` and the nearest applicable rules.

For this Claude Code checkout, use role instructions as files. Read the
applicable skill and its linked `references/role-instructions.md` directly.
Keep the tracked `.codex/agents/` files for repository compatibility and
provenance. Leave Claude custom subagents unregistered and unused, including
any supplied by personal settings or plugins for the same roles. This local
execution choice takes precedence over Codex-specific agent selection.

Use the [local migration guide](docs/claude-migration.md) for slash invocation
and configuration checks. For Contractor and Verifier, apply the `claude-code` entries in
[role-presets.json](role-presets.json). Root and other subagents use Sonnet with
high effort during migration.

A routing or instruction-reading check does not authorize a governed run.
For an authorized governed run, the role IDs, assignment binding, write
boundaries and independent verification still apply. The documented
`general-purpose` executor for a new dispatch-bound control `1.2` run is viable
only if the host can satisfy the real identity, dispatch/return evidence and
assigned-file requirements. Keep the Verifier separate from Root, Contractor,
and implementation, integration or repair contributors. If the host cannot
meet those requirements, stop at the affected gate and report the blocker.
