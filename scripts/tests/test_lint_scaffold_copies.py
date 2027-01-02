"""This repository's own `.bc-agent/scripts/` copies must match the shipped scaffold scripts."""

import importlib.util
from pathlib import Path
import sys


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_scaffold_copies_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


def make_tree(root: Path, repo: dict[str, bytes], shipped: dict[str, bytes]) -> None:
    for folder, files in ((".bc-agent/scripts", repo), ("concepts/bc-setup-project/body", shipped)):
        (root / folder).mkdir(parents=True, exist_ok=True)
        for name, data in files.items():
            (root / folder / name).write_bytes(data)


def errors(root: Path) -> list[str]:
    issues = []
    lint.lint_scaffold_copies(issues, root)
    return [i.message for i in issues if i.severity == "ERROR"]


def test_drifted_copy_is_an_error_naming_the_file(tmp_path):
    make_tree(tmp_path, {"work_index.py": b"old\n"}, {"work_index.py": b"new\n"})
    found = errors(tmp_path)
    assert len(found) == 1
    assert ".bc-agent/scripts/work_index.py" in found[0]


def test_identical_copies_pass(tmp_path):
    make_tree(tmp_path, {"work_index.py": b"same\n"}, {"work_index.py": b"same\n"})
    assert errors(tmp_path) == []


def test_repo_only_script_is_not_compared(tmp_path):
    make_tree(tmp_path, {"local_helper.py": b"x\n"}, {"work_index.py": b"y\n"})
    assert errors(tmp_path) == []


def test_this_repository_copies_match():
    assert errors(SCRIPTS.parent) == []
