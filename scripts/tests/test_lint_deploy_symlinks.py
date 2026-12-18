"""Dangling deploy links: errors for links this machine should resolve, warnings for links
that point outside the home folder (installed by another machine's system packages) and for
links that deploy from a checkout other than the tree under test."""

import importlib.util
import os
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
        self.checkout = self.home / "Sync/concepts-checkout"
        self.private = self.home / ".config/agent-concepts/concepts"
        for patcher in (patch.object(lint, "KNOWN_DEPLOY_DIRS", [self.skills]),
                        patch.object(Path, "home", return_value=self.home),
                        patch.object(lint, "ROOT", self.checkout),
                        patch.object(lint, "PRIVATE_CONCEPTS", self.private)):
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
        (self.skills / "retired").symlink_to("../../../Sync/concepts-checkout/concepts/retired/body")
        [(level, message)] = self.issues()
        self.assertEqual(level, "ERROR")
        self.assertIn("dangling deploy symlink", message)

    def test_dangling_link_into_another_checkout_is_not_checked_here(self):
        (self.skills / "new-skill").symlink_to("../../../Projects/other/concepts/new-skill/body")
        (self.skills / "alias").symlink_to("../../../Projects/other/concepts/new-skill/body")
        [(level, message)] = self.issues()
        self.assertEqual(level, "WARN")
        self.assertIn("2 deploy links not checked here", message)
        self.assertIn(str(self.home / "Projects/other"), message)
        self.assertIn(f"the tree under test is {self.checkout}", message)

    def test_alias_into_the_tree_under_test_stays_an_error(self):
        (self.skills / "old-name").symlink_to("../../../Sync/concepts-checkout/concepts/new-name/body")
        [(level, message)] = self.issues()
        self.assertEqual(level, "ERROR")
        self.assertIn("dangling deploy symlink", message)

    def test_checkout_through_a_symlinked_path_is_the_same_checkout(self):
        self.checkout.mkdir(parents=True)
        (self.home / "alias-path").symlink_to(self.checkout)
        (self.skills / "retired").symlink_to("../../../alias-path/concepts/retired/body")
        [(level, message)] = self.issues()
        self.assertEqual(level, "ERROR")

    def test_private_concept_links_keep_todays_behaviour(self):
        (self.private / "mine/body").mkdir(parents=True)
        (self.skills / "mine").symlink_to("../../../.config/agent-concepts/concepts/mine/body")
        self.assertEqual(self.issues(), [])
        (self.skills / "gone").symlink_to("../../../.config/agent-concepts/concepts/gone/body")
        [(level, message)] = self.issues()
        self.assertEqual(level, "ERROR")
        self.assertIn("gone", message)

    def test_symlinked_deploy_folder_with_relative_link_into_root_stays_an_error(self):
        real = self.home / "deep/er/real-pi"
        (real / "agent/skills").mkdir(parents=True)
        (self.home / ".claude").symlink_to(real)
        skills = self.home / ".claude/agent/skills"
        (self.checkout / "concepts").mkdir(parents=True)
        spec = importlib.util.spec_from_file_location("deploy_under_test", SCRIPTS / "deploy-local-skills.py")
        deploy = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(deploy)
        (skills / "retired").symlink_to(deploy.rel_target(self.checkout / "concepts/retired/body", skills))
        with patch.object(lint, "KNOWN_DEPLOY_DIRS", [skills]):
            [(level, message)] = self.issues()
        self.assertEqual(level, "ERROR")
        self.assertIn("dangling deploy symlink", message)


class MissingDeployLinkStatusTests(unittest.TestCase):
    """lint_status: a deployed concept with no link is an ERROR only when links deploy from this tree."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.skills = self.home / ".pi/agent/skills"
        self.skills.mkdir(parents=True)
        self.checkout = self.home / "checkout"
        for name, deployed in (("present", "yes"), ("absent", "2026-12-18")):
            (self.checkout / "concepts" / name / "body").mkdir(parents=True)
            (self.checkout / "concepts" / name / "body/SKILL.md").write_text("x\n")
            (self.checkout / "concepts" / name / "CONCEPT.md").write_text(
                f"---\ntest_kind: pressure\ntest_status: pass\ntested: 2026-12-18\ndeployed: {deployed}\n---\n")
        for patcher in (patch.object(lint, "KNOWN_DEPLOY_DIRS", [self.skills]),
                        patch.object(Path, "home", return_value=self.home),
                        patch.object(lint, "ROOT", self.checkout),
                        patch.object(lint, "PRIVATE_CONCEPTS", self.home / "private")):
            patcher.start()
            self.addCleanup(patcher.stop)

    def deploy_issues(self):
        found = []
        lint.lint_status(found)
        return [(i.severity, i.message) for i in found if "deploy" in i.message]

    def test_links_from_another_checkout_make_a_missing_link_not_checked_here(self):
        other = self.home / "other/concepts/present/body"
        other.mkdir(parents=True)
        (self.skills / "present").symlink_to(other)
        [(level, message)] = self.deploy_issues()
        self.assertEqual(level, "WARN")
        self.assertIn("not checked here", message)
        self.assertIn("absent", message)
        self.assertIn(str(self.checkout), message)

    def test_links_from_the_tree_under_test_keep_the_error(self):
        (self.skills / "present").symlink_to(self.checkout / "concepts/present/body")
        [(level, message)] = self.deploy_issues()
        self.assertEqual(level, "ERROR")
        self.assertIn("absent: deployed:2026-12-18 but no deploy symlink exists", message)


if __name__ == "__main__":
    unittest.main()
