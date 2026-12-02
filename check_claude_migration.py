"""Check the Claude Code migration files without starting Claude or ITP."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent


def frontmatter(path: Path) -> str:
    opening, metadata, _ = path.read_text(encoding="utf-8").split("---", 2)
    if opening.strip() or not metadata.strip():
        raise ValueError(f"Invalid skill frontmatter in {path.relative_to(ROOT)}")
    return metadata


def check() -> None:
    canonical = {
        skill.parent.name: skill
        for skill in (ROOT / ".agents/skills").glob("*/SKILL.md")
    }
    entries = {
        skill.parent.name: skill
        for skill in (ROOT / ".claude/skills").glob("*/SKILL.md")
    }
    required = {"intent-tool-pipeline", "author-product-contract", "independent-verification"}
    if missing := sorted(required - canonical.keys()):
        raise ValueError(f"Missing canonical ITP skills: {missing}.")
    if canonical.keys() != entries.keys():
        missing = sorted(canonical.keys() - entries.keys())
        extra = sorted(entries.keys() - canonical.keys())
        raise ValueError(f"Project skill entries differ. Missing: {missing}. Extra: {extra}.")

    for name, source in sorted(canonical.items()):
        entry = entries[name]
        if frontmatter(entry) != frontmatter(source):
            raise ValueError(f"Skill metadata differs for {name}.")
        if source.relative_to(ROOT).as_posix() not in entry.read_text(encoding="utf-8"):
            raise ValueError(f"Skill {name} lacks its canonical instruction path.")

    instructions = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    if "@AGENTS.md" not in instructions.splitlines() or not (ROOT / "AGENTS.md").is_file():
        raise ValueError("The root AGENTS.md import is missing.")
    if (ROOT / ".claude/agents").exists():
        raise ValueError("Unexpected Claude custom-agent directory.")
    for name in ("author-product-contract", "independent-verification"):
        role_instructions = canonical[name].parent / "references/role-instructions.md"
        if not role_instructions.is_file():
            raise ValueError(f"Missing role instructions for {name}.")

    print(f"PASS: AGENTS.md import, {len(entries)} skill entries, and direct role instruction paths.")
    print("Run the one Claude Code routing prompt in docs/claude-migration.md.")


if __name__ == "__main__":
    try:
        check()
    except (OSError, ValueError) as error:
        raise SystemExit(f"FAIL: {error}") from None
