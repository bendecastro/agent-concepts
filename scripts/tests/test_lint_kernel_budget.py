"""The always-loaded kernel body must stay within its UTF-8 byte budget."""

import importlib.util
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from hypothesis import example, given, settings, strategies as st


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_kernel_budget_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


def write_kernel(root: Path, content: bytes) -> None:
    path = root / "concepts/agent-kernel/body/AGENT-KERNEL.md"
    path.parent.mkdir(parents=True)
    path.write_bytes(content)


def errors(root: Path) -> list[str]:
    issues = []
    lint.lint_kernel_budget(issues, root)
    return [i.message for i in issues if i.severity == "ERROR"]


def test_many_short_lines_pass(tmp_path):
    write_kernel(tmp_path, b"x\n" * 500)
    assert errors(tmp_path) == []


def test_one_long_line_fails(tmp_path):
    write_kernel(tmp_path, b"x" * 40_000)
    assert len(errors(tmp_path)) == 1


def test_published_budget_rejects_one_extra_byte(tmp_path):
    budget = 18_577
    write_kernel(tmp_path, b"x" * (budget + 1))
    message, = errors(tmp_path)
    assert f"budget of {budget} bytes" in message


def test_exact_budget_passes(tmp_path):
    write_kernel(tmp_path, b"x" * lint.MAX_KERNEL_BYTES)
    assert errors(tmp_path) == []


def test_multibyte_overflow_explains_how_to_resolve_it(tmp_path):
    write_kernel(tmp_path, b"x" * (lint.MAX_KERNEL_BYTES - 1) + "é".encode("utf-8"))
    message, = errors(tmp_path)
    assert "concepts/agent-kernel/body/AGENT-KERNEL.md" in message
    assert f"{lint.MAX_KERNEL_BYTES + 1} bytes" in message
    assert f"{lint.MAX_KERNEL_BYTES} bytes" in message
    assert "shorten or delete text first" in message
    assert "owner's consent" in message
    assert "test results in concepts/agent-kernel/CONCEPT.md" in message
    assert "added text improves behaviour" in message


@settings(deadline=None)
@given(text=st.text(max_size=1000), difference=st.integers(-10, 10))
@example(text="\r\n", difference=1)
@example(text="é", difference=0)
def test_error_iff_utf8_bytes_exceed_budget(text, difference):
    content = text.encode("utf-8").ljust(lint.MAX_KERNEL_BYTES + difference)
    with TemporaryDirectory() as directory:
        root = Path(directory)
        write_kernel(root, content)
        assert bool(errors(root)) == (difference > 0)


def test_real_kernel_is_within_budget():
    assert errors(SCRIPTS.parent) == []
