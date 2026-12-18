"""Dangling deploy links: errors for links this machine should resolve, warnings for links
that point outside the home folder (installed by another machine's system packages)."""

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


class DanglingDeployLinkTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.skills = self.home / ".pi/agent/skills"
        self.skills.mkdir(parents=True)
        for patcher in (patch.object(lint, "KNOWN_DEPLOY_DIRS", [self.skills]),
                        patch.object(Path, "home", return_value=self.home)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def issues(self):
        found = []
        lint.lint_deploy_symlinks(found)
        return [(i.severity, i.message) for i in found]

    def test_link_into_missing_system_folder_is_a_warning(self):
        (self.skills / "vendor-skill").symlink_to("/nonexistent-agent-concepts-test/skills/vendor-skill")
        [(level, message)] = self.issues()
        self.assertEqual(level, "WARN")
        self.assertIn("outside the home folder", message)

    def test_dangling_link_inside_home_stays_an_error(self):
        (self.skills / "retired").symlink_to("../../../Sync/concepts/retired/body")
        [(level, message)] = self.issues()
        self.assertEqual(level, "ERROR")
        self.assertIn("dangling deploy symlink", message)


if __name__ == "__main__":
    unittest.main()
