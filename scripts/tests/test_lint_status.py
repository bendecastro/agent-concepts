"""Check the explanation printed with partial concept results."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lint


def test_partial_status_explains_failed_and_unrun_checks(tmp_path, monkeypatch):
    monkeypatch.setattr(lint, 'ROOT', tmp_path)
    concept = tmp_path / 'concepts/example/CONCEPT.md'
    concept.parent.mkdir(parents=True)
    concept.write_text('---\ntest_kind: pressure\ntest_status: partial\ntested: 2026-12-24\ndeployed: yes\n---\n')
    page = lint.render_status_doc()
    assert 'failed' in page and 'never run' in page
