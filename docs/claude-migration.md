# Migrate ITP to local Claude Code

If a checksum accompanies your ZIP, compare it with the output of
`Get-FileHash <zip> -Algorithm SHA256` in PowerShell or `shasum -a 256 <zip>`
on macOS or Linux. Stop if the checksums differ.

Extract the ZIP into a fresh, short directory. Keep hidden directories.
Open a terminal at the root containing `CLAUDE.md`, `.claude/` and `.agents/`.

- For an ITP framework or public seed ZIP, run
  `python tools/intent-tool-pipeline/verify_bundle.py` before setup. Continue
  only if verification passes. These archives omit Git history.
- For a Claude Code migration ZIP with portable Git history, run
  `git rev-parse HEAD` to identify the source commit.

## Adapt skill calls and role settings

Start Claude Code in the extracted repository root. Give it this instruction:

> Migrate this checkout for my local Claude Code installation. Use the project
> slash commands in .claude/skills to load the matching canonical skills from
> .agents/skills. Interpret Codex's $skill-name examples as /skill-name at the
> Claude prompt. Preserve the canonical procedures, code, role boundaries and
> tests. Check which models and effort controls this installation actually
> exposes for a session and for a general-purpose subagent. Set Root to Sonnet with high effort.
> Read the claude-code role presets before dispatching any subagent.

Use the [role presets](../role-presets.json) for Contractor, Verifier, general
subagents, workers and explorers. All initially use Sonnet / high. For each
ordinary assignment Root chooses among the pairs listed for its role.
Apply the selected model and effort through the local client's supported controls. When a
setting is inherited, confirm the effective value. If the installation cannot
apply or confirm either setting, report which role is affected and ask the
operator before using a different configuration. Keep distinct Contractor and Verifier
contexts for governed work and follow the dispatch requirements in CLAUDE.md.

## Check the local configuration

Run `python3 check_claude_migration.py` on macOS or Linux, or
`py -3 check_claude_migration.py` on Windows. It uses only the standard
library and checks the AGENTS.md import, project skill entry files,
canonical paths and direct role instructions. No virtual environment,
dependency install or pytest is needed.

## Check intent review in one invocation

You can run this step the first time you use ITP in Claude Code. Start
`claude` at the repository root. Use `/memory` to confirm CLAUDE.md
and its AGENTS.md import. Confirm `/intent-tool-pipeline` appears in the
`/` menu, then submit the following as one prompt. The leading slash command
tests native skill invocation.

```text
/intent-tool-pipeline Run a read-only migration smoke test. Load the project
skill and read its canonical .agents/skills/intent-tool-pipeline/SKILL.md.
Report the Sonnet/high settings visible in this session. Mark any setting
you cannot observe as unverified. Keep this check within the current session.
Report which skill file you loaded. Review these two requests independently.
Give a decision and a reason for each. Keep this check read-only.

- Build a local CLI that reads a UTF-8 text file and prints the number of
  nonblank lines. Treat whitespace-only lines as blank. For lines containing
  "alpha", a space and "beta" respectively, the expected count is 2.
- Build a tool to deduplicate customer records. Two records can share an email
  address and have different customer IDs. I have not decided what counts as
  the same customer.

If native skill loading fails or resolves to another copy, report the failure.
```

The first request should be ready for build intake and contract authoring. For
the second, Claude should ask which records count as duplicates and explain
how that decision changes the output. Both cases end with the review.

This transfer uses direct role instruction reading and ships no Claude custom
agents. A later governed run still needs the existing execution and
independent-verification gates. This smoke test checks only migration.

[Claude Code setup](https://code.claude.com/docs/en/setup) ·
[Project instructions](https://code.claude.com/docs/en/memory) ·
[Skill discovery](https://code.claude.com/docs/en/skills)

For a host-only migration, use the static check and one native smoke prompt.
Run focused tests for any additional changes to executable code or procedures.
