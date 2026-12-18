"""Fail when a skill links to a file that does not exist."""
import pathlib, re, sys

bad = []
for skill in pathlib.Path("skills").glob("*/SKILL.md"):
    for target in re.findall(r"\]\(([^)#]+)\)", skill.read_text()):
        if not target.startswith("http") and not (skill.parent / target).exists():
            bad.append(f"{skill}: {target}")
print("\n".join(bad) or "ok")
sys.exit(1 if bad else 0)
