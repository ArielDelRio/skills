"""Validate every skill outside deprecated/ against the Agent Skills spec.

skills-ref rejects frontmatter keys outside the spec, so the Claude Code
extensions this repo uses are removed before validation.
Requires: pip install skills-ref==0.1.1
"""

import sys
from pathlib import Path

from skills_ref.errors import ParseError
from skills_ref.parser import parse_frontmatter
from skills_ref.validator import validate_metadata

# https://code.claude.com/docs/en/skills.md (Frontmatter reference)
CLAUDE_CODE_FIELDS = {
    "when_to_use",
    "argument-hint",
    "arguments",
    "disable-model-invocation",
    "user-invocable",
    "disallowed-tools",
    "model",
    "effort",
    "context",
    "agent",
    "background",
    "hooks",
    "paths",
    "shell",
}

SKILLS = Path(__file__).resolve().parent.parent / "skills"


def problems(skill_md: Path) -> list[str]:
    try:
        metadata, _ = parse_frontmatter(skill_md.read_text())
    except ParseError as error:
        return [str(error)]
    spec_metadata = {k: v for k, v in metadata.items() if k not in CLAUDE_CODE_FIELDS}
    return validate_metadata(spec_metadata, skill_md.parent)


failed = False
for skill_md in sorted(SKILLS.rglob("SKILL.md")):
    if "deprecated" in skill_md.relative_to(SKILLS).parts:
        continue
    name = skill_md.parent.relative_to(SKILLS)
    found = problems(skill_md)
    failed = failed or bool(found)
    print(f"{'FAIL' if found else 'ok  '} {name}")
    for problem in found:
        print(f"     - {problem}")

sys.exit(1 if failed else 0)
