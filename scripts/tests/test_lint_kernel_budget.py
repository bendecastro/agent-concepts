"""The always-loaded kernel body must stay within its line cap (work item 111)."""

import importlib.util
from pathlib import Path
import sys


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_kernel_budget_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


def write_kernel(root: Path, lines: int) -> None:
    path = root / "concepts/agent-kernel/body/AGENT-KERNEL.md"
    path.parent.mkdir(parents=True)
    path.write_text("".join(f"line {n}\n" for n in range(lines)))


def errors(root: Path) -> list[str]:
    issues = []
    lint.lint_kernel_budget(issues, root)
    return [i.message for i in issues if i.severity == "ERROR"]


def test_kernel_at_cap_passes(tmp_path):
    write_kernel(tmp_path, lint.MAX_KERNEL_LINES)
    assert errors(tmp_path) == []


def test_kernel_below_cap_passes(tmp_path):
    write_kernel(tmp_path, lint.MAX_KERNEL_LINES - 1)
    assert errors(tmp_path) == []


def test_kernel_above_cap_is_an_error_naming_both_counts(tmp_path):
    write_kernel(tmp_path, lint.MAX_KERNEL_LINES + 1)
    found = errors(tmp_path)
    assert len(found) == 1
    assert f"{lint.MAX_KERNEL_LINES + 1} lines" in found[0]
    assert f"cap {lint.MAX_KERNEL_LINES}" in found[0]


def test_real_kernel_is_within_cap():
    assert errors(SCRIPTS.parent) == []
