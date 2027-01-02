"""Isolated fixtures for the optional private personal-terms denylist."""

import importlib.util
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from hypothesis import example, given, strategies as st


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


class PersonalTermsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "home"
        self.repo = Path(temp.name) / "repo"
        self.home.mkdir()
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        env = patch.dict(os.environ, {"HOME": str(self.home)})
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("AGENT_CONCEPTS_PERSONAL_TERMS", None)
        self.config = self.home / ".config/agent-concepts/personal-terms.txt"

    def track(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        subprocess.run(["git", "-C", str(self.repo), "add", name], check=True)

    def deny(self, text, path=None):
        path = path or self.config
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def check(self):
        issues = []
        lint.lint_personal_terms(issues, self.repo)
        return issues

    def test_evidence_skipped_and_body_warned(self):
        self.deny("fakehost\n")
        for name in ("docs/research/raw/a.md", "docs/research/topic/evidence/a.md", "concepts/x/body/a.md", "other.md"):
            self.track(name, "fakehost\n")
        issues = self.check()
        self.assertEqual([(i.severity, i.message.split(":")[0]) for i in issues], [
            ("WARN", "personal term in concepts/x/body/a.md"),
            ("ERROR", "personal term in other.md")])

    def test_non_git_repository_warns(self):
        self.deny("fakehost\n")
        issues = []
        lint.lint_personal_terms(issues, self.home)
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].severity, "WARN")

    def test_empty_matching_regex_warns_and_other_terms_still_work(self):
        self.deny("re:x*\nfakehost\n")
        self.track("a.md", "fakehost ! !\n")
        issues = self.check()
        self.assertEqual([i.severity for i in issues], ["WARN", "ERROR"])
        self.assertIn("a.md:1", issues[1].message)

    def test_transcripts_skipped_and_mixed_results_warn(self):
        self.deny("fakehost\n")
        self.track("concepts/agent-kernel/tests/pressure-concurrent-sessions/with.txt", "fakehost\n")
        self.track("concepts/agent-kernel/tests/pressure-full-suite-owner.md", "fakehost\n")
        issues = self.check()
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].severity, "WARN")
        self.assertIn("pressure-full-suite-owner.md", issues[0].message)

    def test_mixed_smoke_result_warns(self):
        self.deny("fakehost\n")
        self.track("concepts/agent-kernel/tests/codex-smoke-2026-06-12.md", "fakehost\n")
        self.assertEqual([i.severity for i in self.check()], ["WARN"])

    def test_absent_denylist_is_skipped(self):
        self.track("a.md", "fakehost is here\n")
        self.assertEqual(self.check(), [])

    @given(st.one_of(st.none(), st.lists(st.sampled_from(("", " \t", "# comment", "  # comment"))).map("\n".join)))
    @example(None)  # /dev/null
    @example("")
    @example("  # comment\n")
    def test_only_required_mode_rejects_a_list_with_no_terms(self, contents):
        if contents is not None:
            self.deny(contents)
        with patch.dict(os.environ, {"AGENT_CONCEPTS_PERSONAL_TERMS": os.devnull if contents is None else str(self.config)}):
            required = []
            lint.lint_personal_terms(required, self.repo, required=True)
            self.assertEqual((self.check(), [(i.severity, "no usable terms" in i.message) for i in required]),
                             ([], [("ERROR", True)]))

    def required(self):
        issues = []
        lint.lint_personal_terms(issues, self.repo, required=True)
        return [(i.severity, i.message) for i in issues]

    def test_required_mode_scans_the_staged_snapshot(self):
        self.deny("fakehost\n")
        self.track("a.md", "fakehost\n")
        (self.repo / "a.md").write_text("clean\n")  # The next commit still takes the staged bytes.
        self.assertIn(("ERROR", "personal term in a.md:1: 'fakehost'"), self.required())

    def test_required_mode_rejects_unstaged_tracked_changes(self):
        self.deny("fakehost\n")
        self.track("a.md", "clean\n")
        self.track("b.md", "clean\n")
        (self.repo / "a.md").write_text("fakehost\n")  # `git commit -a` would ship this.
        (self.repo / "b.md").unlink()
        self.assertEqual(self.required(), [("ERROR", "personal terms: tracked files differ from the staged "
                                           "snapshot (a.md, b.md); stage or restore them before the release check")])
        # Plain lint still reads the working copy and skips what it cannot read.
        self.assertEqual([(i.severity, i.message) for i in self.check()],
                         [("ERROR", "personal term in a.md:1: 'fakehost'")])

    def test_required_mode_reads_symlinks_and_skips_submodules_from_git(self):
        self.deny("fakehost\n")
        (self.repo / "link").symlink_to("missing/fakehost")  # Dangling: only git holds its text.
        subprocess.run(["git", "-C", str(self.repo), "add", "link"], check=True)
        sub = self.repo / "sub"
        subprocess.run(["git", "init", "-q", str(sub)], check=True)
        subprocess.run(["git", "-C", str(sub), "-c", "user.name=t", "-c", "user.email=t@t",
                        "commit", "-q", "--allow-empty", "-m", "fakehost"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "add", "sub"], check=True, capture_output=True)
        self.assertEqual(self.required(), [("ERROR", "personal term in link:1: 'fakehost'")])

    def test_hit_reports_file_line_and_matched_term_only(self):
        self.deny("# comment\nfakehost\nsecretthing\n")
        self.track("log.md", "ok\nran on FakeHost today\n")
        issues = self.check()
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].severity, "ERROR")
        self.assertIn("log.md:2", issues[0].message)
        self.assertIn("FakeHost", issues[0].message)
        self.assertNotIn("secretthing", issues[0].message)

    def test_ordered_matches_equal_full_scan(self):
        self.track("a.md", "")
        terms = st.sampled_from(("Fake", "fake-42", "a+b", "~/path", "i", "s", "k", "café", "�",
                                 "re:^fake-[0-9]+$", "re:fake-[0-9]", "re:(ab)"))
        chunks = st.sampled_from(("FAKE", "fake-42", "a+b", "~/Path", "CAFÉ", "ab", "\u0130", "\u0131", "\u017f", "\u212a",
                                  "_", "é", "0", ".", " ", "\n", "\r", "\u2028")).map(str.encode)

        @given(st.lists(terms, min_size=1, max_size=8),
               st.lists(chunks | st.binary(max_size=4), max_size=20).map(b"".join))
        @example(["i"], "\u0130".encode())
        @example(["i"], "\u0131".encode())
        @example(["s"], "\u017f".encode())
        @example(["k"], "\u212a".encode())
        @example(["Fake", "fake-42", "re:fake-[0-9]+"], b"FAKE-42 fake-42")
        @example(["absent", "re:^fake-[0-9]+$"], b"first\nfake-42")
        @example(["absent", "café", "�"], b"\xff CAF\xc3\x89")
        @example(["a+b"], b"\xff A+B")
        @example(["absent"], b"clean")
        def compare(entries, data):
            self.deny("\n".join(entries))
            (self.repo / "a.md").write_bytes(data)
            alternatives = [t[3:] if t.startswith("re:") else re.escape(t) for t in entries]
            pattern = re.compile(r"(?<!\w)(?:" + "|".join(alternatives) + r")(?!\w)", re.IGNORECASE)
            lines = [] if b"\0" in data else data.decode(errors="replace").splitlines()
            expected = [("ERROR", f"personal term in a.md:{n}: {m.group()!r}")
                        for n, line in enumerate(lines, 1) for m in pattern.finditer(line)]
            self.assertEqual([(i.severity, i.message) for i in self.check()], expected)

        compare()

    def test_word_boundaries(self):
        self.deny("fakehost\n~/Fake\n$HOME/Fake\n")
        self.track("a.md", "fakehostname\nunfakehost\n~/Faker\n")
        self.assertEqual(self.check(), [])
        self.track("b.md", "see ~/Fake/x and $HOME/Fake.\n")
        self.assertEqual(len(self.check()), 2)

    def test_regex_prefix(self):
        self.deny("re:fake-[0-9]+\n")
        self.track("a.md", "fake-42\n")
        self.assertEqual(len(self.check()), 1)

    def test_env_override_path(self):
        other = self.home / "elsewhere.txt"
        self.deny("fakehost\n", other)
        self.track("a.md", "fakehost\n")
        with patch.dict(os.environ, {"AGENT_CONCEPTS_PERSONAL_TERMS": str(other)}):
            self.assertEqual(len(self.check()), 1)

    def test_untracked_and_binary_files_ignored(self):
        self.deny("fakehost\n")
        (self.repo / "untracked.md").write_text("fakehost\n")
        (self.repo / "bin.dat").write_bytes(b"\x00fakehost")
        subprocess.run(["git", "-C", str(self.repo), "add", "bin.dat"], check=True)
        self.assertEqual(self.check(), [])


if __name__ == "__main__":
    unittest.main()
