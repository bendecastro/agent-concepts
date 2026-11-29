"""An open work item's ## Outcome links may resolve from the done month folder it will move to."""

import importlib.util
from pathlib import Path
import sys
from unittest.mock import patch

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_outcome_links_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


@pytest.fixture
def repo(tmp_path):
    # ../../../scripts/x.py resolves from work/3-done/<month>/ but not from work/2-active/.
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "x.py").write_text("")
    (tmp_path / "work" / "2-active").mkdir(parents=True)
    with patch.object(lint, "ROOT", tmp_path):
        yield tmp_path


def broken_links(item_text, root):
    (root / "work" / "2-active" / "001-item.md").write_text(item_text)
    issues = []
    lint.lint_links(issues)
    return sorted(i.message for i in issues if i.severity == "ERROR")


def test_outcome_link_resolving_from_done_month_is_accepted(repo):
    assert broken_links("# Item\n\n## Outcome\nSee [x](../../../scripts/x.py).\n", repo) == []


def test_outcome_link_resolving_from_neither_folder_still_errors(repo):
    assert broken_links("# Item\n\n## Outcome\nSee [y](../../../scripts/missing.py).\n", repo) == [
        "broken markdown link in work/2-active/001-item.md: ../../../scripts/missing.py"]


def test_link_outside_outcome_resolving_only_from_done_errors(repo):
    text = "# Item\n\n## Steps\nSee [x](../../../scripts/x.py).\n\n## Outcome\nDone.\n"
    assert broken_links(text, repo) == [
        "broken markdown link in work/2-active/001-item.md: ../../../scripts/x.py"]


def test_section_after_outcome_keeps_todays_check(repo):
    text = "# Item\n\n## Outcome\nDone.\n\n## Notes\nSee [x](../../../scripts/x.py).\n"
    assert broken_links(text, repo) == [
        "broken markdown link in work/2-active/001-item.md: ../../../scripts/x.py"]
