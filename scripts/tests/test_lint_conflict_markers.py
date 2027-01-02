"""Committed merge-conflict markers in tracked files must fail lint."""

import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile

from hypothesis import HealthCheck, given, settings, strategies as st


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_conflict_markers_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


def make_repo(root: Path, files: dict[str, bytes]) -> None:
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    for name, data in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)


def errors(root: Path) -> list[str]:
    issues = []
    lint.lint_conflict_markers(issues, root)
    return sorted(i.message for i in issues if i.severity == "ERROR")


CONFLICT = b"intro\n<<<<<<< HEAD\nours\n=======\ntheirs\n>>>>>>> branch\nend\n"


def test_conflict_block_reports_each_marker_with_line_number(tmp_path):
    make_repo(tmp_path, {"log.md": CONFLICT})
    found = errors(tmp_path)
    assert len(found) == 3
    assert any("log.md:2" in m for m in found)
    assert any("log.md:4" in m for m in found)
    assert any("log.md:6" in m for m in found)


def test_setext_heading_underline_is_not_flagged(tmp_path):
    make_repo(tmp_path, {"doc.md": b"Title\n=======\n\nbody\n"})
    assert errors(tmp_path) == []


def test_indented_markers_are_not_flagged(tmp_path):
    make_repo(tmp_path, {"doc.md": b"    <<<<<<< HEAD\n    >>>>>>> x\n"})
    assert errors(tmp_path) == []


def test_untracked_file_is_not_scanned(tmp_path):
    make_repo(tmp_path, {"kept.md": b"clean\n"})
    (tmp_path / "scratch.md").write_bytes(CONFLICT)
    assert errors(tmp_path) == []


def test_raw_and_evidence_captures_are_exempt(tmp_path):
    make_repo(tmp_path, {
        "docs/research/raw/source.md": CONFLICT,
        "docs/research/2026-01-01-topic/evidence/run.md": CONFLICT,
    })
    assert errors(tmp_path) == []


def test_binary_and_non_utf8_files_are_skipped(tmp_path):
    make_repo(tmp_path, {"blob.bin": b"\x00\xff" + CONFLICT, "latin.txt": b"\xe9\n" + CONFLICT})
    assert errors(tmp_path) == []


line_text = st.text(alphabet="abc #-*=>< ", max_size=20).filter(
    lambda s: not s.startswith(("<<<<<<<", ">>>>>>>")))
setext_doc = st.lists(
    st.one_of(line_text, st.just("======="), st.just("Heading\n=======")), max_size=15
).map(lambda lines: "\n".join(lines) + "\n")


@settings(max_examples=50, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(setext_doc)
def test_clean_text_with_setext_underlines_has_no_errors(tmp_path, doc):
    # Hypothesis reuses tmp_path across examples, so each example gets its own repo inside it.
    with tempfile.TemporaryDirectory(dir=tmp_path) as temp:
        root = Path(temp)
        make_repo(root, {"doc.md": doc.encode()})
        assert errors(root) == []


@settings(max_examples=50, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(setext_doc, setext_doc, st.text(alphabet="abc ", max_size=10))
def test_injected_conflict_block_is_always_flagged(tmp_path, before, after, label):
    doc = before + f"<<<<<<< {label}\nours\n=======\ntheirs\n>>>>>>> {label}\n" + after
    start = before.count("\n") + 1
    # Hypothesis reuses tmp_path across examples, so each example gets its own repo inside it.
    with tempfile.TemporaryDirectory(dir=tmp_path) as temp:
        root = Path(temp)
        make_repo(root, {"doc.md": doc.encode()})
        found = errors(root)
    for line in (start, start + 2, start + 4):
        assert any(f"doc.md:{line}" in m for m in found), (line, found)
