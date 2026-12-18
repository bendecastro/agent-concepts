"""The published starter items can be filed in a freshly scaffolded work folder."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

BODY = Path(__file__).resolve().parents[1] / "body"


@pytest.fixture
def project(tmp_path):
    root = tmp_path / "demo"
    root.mkdir()
    try:
        subprocess.run(
            [sys.executable, str(BODY / "scaffold.py"), "--root", str(root),
             "--slug", "demo", "--date", "2026-01-02", "--archetype", "code"],
            check=True, capture_output=True, text=True,
        )
        yield root
    finally:
        shutil.rmtree(root)


def published_starters():
    reference = (BODY / "starter-items.md").read_text(encoding="utf-8")
    return {slug: (folder, text) for slug, folder, text in re.findall(
        r"^## ([a-z-]+)\n\nApplies when: [^\n]+\n\nFile in: `(work-[a-z]+)`\.\n\n```markdown\n(.*?)^```$",
        reference, re.MULTILINE | re.DOTALL,
    )}


def file_starters(project, expected):
    """File each expected starter item in order and run the project's index check."""
    starters = published_starters()
    work = project / "work"
    items = []
    for number, (slug, (kind, owner_command)) in enumerate(expected.items(), 1):
        role, template = starters[slug]
        assert role == ("work-drafts" if owner_command else "work-ready"), slug
        item = template.replace("{{stage}}", "next").replace("{{date}}", "2026-01-02")
        header, steps_and_outcome = item.split("\n## Steps\n")
        steps, _ = steps_and_outcome.split("\n## Outcome\n")
        assert f"Kind: {kind}" in header.splitlines(), slug
        assert "Source: bc-setup-project" in header.splitlines(), slug
        assert "Planned: bc-setup-project 2026-01-02" in header.splitlines(), slug
        assert "Ready for agent:" not in header, slug
        if owner_command:
            assert any(line.startswith("Needs owner: ") and owner_command in line
                       for line in header.splitlines()), slug
        else:
            step_blocks = re.split(r"(?m)^- \[ \] ", steps.strip())[1:]
            assert step_blocks, slug
            for step in step_blocks:
                assert "Done when" in step and "Out of scope" in step, (slug, step)
        name = f"{number:03d}-{slug}"
        items.append(name)
        (work / ("1-ready" if role == "work-ready" else "1-drafts") / f"{name}.md").write_text(item, encoding="utf-8")

    (work / "order.md").write_text(
        "# Work order\n\n" + "".join(f"{i}. {name}\n" for i, name in enumerate(items, 1)),
        encoding="utf-8",
    )
    index = [sys.executable, str(project / ".bc-agent/scripts/work_index.py")]
    for args in ([], ["--check"]):
        result = subprocess.run(index + args, capture_output=True, text=True)
        assert result.returncode == 0, result.stderr
        assert "warning" not in result.stderr, result.stderr


def test_starter_items_pass_work_index_check(project):
    # Ready items sit above needs-plan items; within each pile Kind order places performance > design and architecture > none.
    expected = {
        "guardrails-setup-checks": ("performance", None),
        "design-inventory": ("design", None),
        "architecture-review": ("architecture", "/bc-improve-codebase-architecture"),
        "issue-triage": ("none", "/bc-idea-to-draft"),
    }
    file_starters(project, expected)


def test_new_project_starter_items_pass_work_index_check(project):
    # The scaffold alone holds no source code: the new or empty project case.
    expected = {
        "guardrails-for-new-project": ("performance", None),
        "design-for-new-project": ("design", None),
    }
    file_starters(project, expected)
    for slug in expected:
        item = published_starters()[slug][1]
        # Each waits for code without blocking other work.
        assert "no code yet" in item.split("\n## Steps\n")[1], slug
        assert "Blocked by: nothing" in item.splitlines(), slug


def test_published_starter_items_are_all_covered():
    assert published_starters().keys() == {
        "architecture-review", "design-inventory", "guardrails-setup-checks",
        "issue-triage", "design-for-new-project", "guardrails-for-new-project",
        "see-your-work",
    }


def test_setup_requires_survey_evidence_and_opt_in_for_starter_items():
    skill = (BODY / "SKILL.md").read_text(encoding="utf-8")
    offer = next(line for line in skill.splitlines() if "see-your-work" in line)
    assert "survey finding" in offer
    assert "unchecked" in offer
    assert "Choosing none is valid" in offer
    assert "as checked boxes" not in offer


def test_see_your_work_starter_item_passes_work_index_check(project):
    file_starters(project, {"see-your-work": ("docs", None)})
    item = published_starters()["see-your-work"][1]
    header = item.split("\n## Steps\n")[0]
    # The person chooses the view; the item records the choice, it ships no view of its own.
    assert any(line.startswith("Needs owner: ") for line in header.splitlines())
    for option in ("work/README.md", "work_index.py --json", "work-data.md"):
        assert option in item, option


def test_setup_offers_see_your_work_unticked():
    skill = (BODY / "SKILL.md").read_text(encoding="utf-8")
    offer = next(line for line in skill.splitlines() if "see-your-work" in line)
    assert "unchecked" in offer
