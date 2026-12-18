"""Lint checks a link whose text is all inline code, and ignores a link example inside a code span."""

import importlib.util
from pathlib import Path
import sys
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


class MarkdownLinkTests(unittest.TestCase):
    def test_link_with_backticked_text_is_checked(self):
        self.assertEqual(["../old/SKILL.md"], lint.markdown_links("See [`old/SKILL.md`](../old/SKILL.md).\n"))

    def test_link_example_inside_a_code_span_is_ignored(self):
        self.assertEqual([], lint.markdown_links("Write `[text](target)` for a link.\n"))


if __name__ == "__main__":
    unittest.main()
