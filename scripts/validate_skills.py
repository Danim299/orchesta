#!/usr/bin/env python3
"""Validates that all skill files in skills/ follow the required format."""
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = ["name", "description"]
SKILLS_DIR = Path(__file__).parent.parent / "skills"

errors: list[str] = []
checked = 0

for skill_file in sorted(SKILLS_DIR.rglob("*.md")):
    relative = skill_file.relative_to(SKILLS_DIR.parent)
    content = skill_file.read_text(encoding="utf-8")
    checked += 1

    if not content.startswith("---"):
        errors.append(f"{relative}: missing frontmatter block")
        continue

    match = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
    if not match:
        errors.append(f"{relative}: malformed frontmatter (no closing ---)")
        continue

    frontmatter = match.group(1)
    for field in REQUIRED_FIELDS:
        if not re.search(rf"^{field}:", frontmatter, re.MULTILINE):
            errors.append(f"{relative}: frontmatter missing '{field}' field")

    body = content[match.end():]
    if not re.search(r"^# .+", body, re.MULTILINE):
        errors.append(f"{relative}: missing H1 title after frontmatter")

if errors:
    print(f"Skill validation failed ({len(errors)} error(s)):\n")
    for error in errors:
        print(f"  {error}")
    sys.exit(1)

print(f"All {checked} skill files passed validation.")
