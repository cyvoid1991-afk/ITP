# ITP migration to local Claude Code

Use the current ITP checkout or extract its migration ZIP into a new short
directory. The migration ZIP includes the tracked checkout and Git history.
It opens directly into the repository root. It excludes virtual environments,
credentials and caches. The Windows packages under the deliverables directory
describe earlier snapshots.

## 1. Check the conversion

If you received the migration ZIP, compare its SHA-256 with the accompanying
checksum before extracting. Use `Get-FileHash <zip> -Algorithm SHA256` in
PowerShell or `shasum -a 256 <zip>` on macOS or Linux. Open a terminal at
the repository root.

Run `python3 check_claude_migration.py` on macOS or Linux, or
`py -3 check_claude_migration.py` on Windows. It uses only the standard
library and checks the AGENTS.md import, project skill entry files,
canonical paths and direct role instructions. No virtual environment,
dependency install or pytest is needed.

## 2. Check Claude Code routing in one invocation

You can run this step the first time you use ITP in Claude Code. Start
`claude` at the repository root. Use `/memory` to confirm CLAUDE.md
and its AGENTS.md import. Confirm `/intent-tool-pipeline` appears in the
`/` menu, then submit the following as one prompt. The leading slash command
tests native skill invocation.

```text
/intent-tool-pipeline Run a read-only migration smoke test. Load the project
skill and read its canonical .agents/skills/intent-tool-pipeline/SKILL.md.
Report the project skill and canonical file you actually loaded. Check these
independent cases and name the selected skill or reason to stay outside ITP.

- A new local tool that requires a verified release.
- An existing tool's small compatible change that qualifies for local delivery.
- An existing product's operator documentation rework.
- A request solely to structure an ambiguous problem.
- A simple ITP framework maintenance task.

Confirm that new governed intake goes directly to contract and that historical
Workflow A is absent from active routing. Use the canonical Markdown for role
guidance. Do not start runs, invoke agents, change files or execute tests.
If native skill loading fails or resolves to another copy, report it as a
failure even if you can read the canonical file manually.
```

Expected routes in order are **build-tool-pipeline → contract**,
**minor-tool-revision**, **rework-product-docs**, **problem-framing** when
structured framing helps, and **ordinary maintenance outside governed delivery**.
Migration passes when the conversion check succeeds and Claude loads the project
skill natively and gives those routes.

This transfer uses direct role instruction reading and ships no Claude custom
agents. A later governed run still needs the existing execution and
independent-verification gates. This smoke test checks only migration.

[Claude Code setup](https://code.claude.com/docs/en/setup) ·
[Project instructions](https://code.claude.com/docs/en/memory) ·
[Skill discovery](https://code.claude.com/docs/en/skills)
