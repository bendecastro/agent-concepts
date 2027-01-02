"""Lint coverage of deployed skills in the README and workflows guide."""

from pathlib import Path
import shutil
import sys

from hypothesis import HealthCheck, example, given, settings, strategies as st
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lint


NAME = "bc-fixture"
SKILL_LINK = f"[{NAME}](concepts/{NAME}/body/SKILL.md)"
SKILLS_HEADING = "### The skills, stage by stage"
SKILL_ROW = f"| {SKILL_LINK} | Does a job. |"
SKILL_TABLE = f"{SKILLS_HEADING}\n\n| Skill | Purpose |\n|---|---|\n{SKILL_ROW}\n"
SLASH_ONLY = "disable-model-invocation: true\n"


@pytest.fixture
def check(tmp_path, monkeypatch):
    monkeypatch.setattr(lint, "ROOT", tmp_path)
    concept = tmp_path / "concepts" / NAME
    (concept / "body").mkdir(parents=True)
    (tmp_path / "docs" / "guides").mkdir(parents=True)

    def run(*, readme, workflows="", deployed="yes", skill_frontmatter=""):
        (concept / "CONCEPT.md").write_text(f"---\ndeployed: {deployed}\n---\n", encoding="utf-8")
        (concept / "body" / "SKILL.md").write_text(
            f"---\nname: {NAME}\n{skill_frontmatter}---\n", encoding="utf-8"
        )
        (tmp_path / "README.md").write_text(readme, encoding="utf-8")
        (tmp_path / "docs" / "guides" / "workflows.md").write_text(workflows, encoding="utf-8")
        issues = []
        lint.lint_skill_documentation(issues)
        return issues

    yield run
    shutil.rmtree(tmp_path)


def test_reports_deployed_skill_without_a_readme_table_row(check):
    issues = check(readme=f"{SKILLS_HEADING}\n\nSee {SKILL_LINK}.\n\n## Other\n\n{SKILL_ROW}\n")
    assert [issue.severity for issue in issues] == ["ERROR"]
    assert NAME in issues[0].message and "README.md" in issues[0].message


def test_undeployed_skill_needs_no_documentation(check):
    assert check(readme=SKILLS_HEADING, deployed="no", skill_frontmatter=SLASH_ONLY) == []


def test_reports_slash_only_skill_without_a_workflows_heading(check):
    issues = check(readme=SKILL_TABLE, workflows=f"## {NAME}\n\nRun `{NAME}`.\n", skill_frontmatter=SLASH_ONLY)
    assert [issue.severity for issue in issues] == ["ERROR"]
    assert NAME in issues[0].message and "docs/guides/workflows.md" in issues[0].message


def test_accepts_slash_only_skill_in_a_combined_workflows_heading(check):
    assert check(readme=SKILL_TABLE, workflows=f"### {NAME} and bc-other\n", skill_frontmatter=SLASH_ONLY) == []


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(in_section=st.booleans(), section_title=st.text(alphabet=" abcdefghijklmnopqrstuvwxyz", min_size=1))
@example(in_section=False, section_title="a")
def test_readme_rows_count_only_in_the_skills_section(check, in_section, section_title):
    other_section = f"\n## Other {section_title}\n\n"
    table = SKILL_TABLE.removeprefix(f"{SKILLS_HEADING}\n\n")
    sections = table + other_section if in_section else other_section + table
    issues = check(readme=f"{SKILLS_HEADING}\n\n{sections}")
    assert [issue.severity for issue in issues] == ([] if in_section else ["ERROR"])


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(
    neighbor=st.text(alphabet="abcdefghijklmnopqrstuvwxyz", min_size=1),
    placement=st.sampled_from(["separate", "prefix", "suffix"]),
)
@example(neighbor="a", placement="prefix")
def test_only_whole_skill_slugs_in_workflows_headings_count(check, neighbor, placement):
    heading = {
        "separate": f"{NAME} and bc-{neighbor}",
        "prefix": f"bc-{neighbor}-{NAME}",
        "suffix": f"{NAME}-{neighbor}",
    }[placement]
    issues = check(readme=SKILL_TABLE, workflows=f"### {heading}\n", skill_frontmatter=SLASH_ONLY)
    assert [issue.severity for issue in issues] == ([] if placement == "separate" else ["ERROR"])
