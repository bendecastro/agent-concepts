"""An inline path with a line suffix (`file:12`, `file:12-14`) names the file, so lint resolves the file."""

import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_line_refs_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


class InlineLineRefTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        root = patch.object(lint, "ROOT", self.repo)
        root.start()
        self.addCleanup(root.stop)
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        (self.repo / "scripts").mkdir()
        (self.repo / "scripts" / "real.py").write_text("x\n")

    def errors(self, text):
        (self.repo / "note.md").write_text(text)
        issues = []
        lint.lint_inline_paths(issues)
        return sorted(i.message for i in issues if i.severity == "ERROR")

    def test_line_suffix_on_existing_file_passes(self):
        self.assertEqual(self.errors("See `scripts/real.py:12` and `scripts/real.py:12-14`.\n"), [])

    def test_line_suffix_on_missing_file_still_fails(self):
        self.assertEqual(self.errors("See `scripts/gone.py:12`.\n"),
                         ["broken inline path in note.md: scripts/gone.py:12"])

    def test_brace_set_still_fails(self):
        self.assertEqual(self.errors("See `scripts/{real,other}.py`.\n"),
                         ["broken inline path in note.md: scripts/{real,other}.py"])


if __name__ == "__main__":
    unittest.main()
