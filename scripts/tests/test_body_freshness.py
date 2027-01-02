#!/usr/bin/env python3
"""Tests for the stale-body check: a concept body committed after its `tested:` date needs a newer result."""

from __future__ import annotations

import io
import itertools
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))

import body_freshness  # noqa: E402
import lint  # noqa: E402
import plugin_manifests  # noqa: E402
import release_check  # noqa: E402

DAY = {1: "2026-01-01", 2: "2026-01-02", 3: "2026-01-03"}
GIT_ENV = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
           "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


class Repo:
    def __init__(self, root: Path):
        self.root = root
        self.git("init", "-q")

    def git(self, *args, env=None):
        return subprocess.run(["git", "-c", "commit.gpgsign=false", *args], cwd=self.root, check=True,
                              capture_output=True, text=True, env={**os.environ, **GIT_ENV, **(env or {})})

    def concept(self, name: str, tested: str) -> None:
        cdir = self.root / "concepts" / name
        (cdir / "body").mkdir(parents=True, exist_ok=True)
        (cdir / "CONCEPT.md").write_text(
            f"---\ntest_kind: pressure\ntest_status: pass\ntested: {tested}\ndeployed: no\n---\n# {name}\n",
            encoding="utf-8")

    def write(self, relative: str, text: str = "x\n") -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self, author: str, committer: str | None = None, message: str = "c") -> None:
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message,
                 env={"GIT_AUTHOR_DATE": f"{author}T12:00:00Z",
                      "GIT_COMMITTER_DATE": f"{committer or author}T12:00:00Z"})


class BodyFreshnessTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.root.mkdir()
        self.repo = Repo(self.root)

    def stale_names(self) -> set[str]:
        return {line.split()[2] for line in body_freshness.problems(self.root)}

    def test_rebased_body_authored_on_tested_day_is_fresh(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[1], committer=DAY[2])
        self.assertEqual(body_freshness.problems(self.root), [])

    def test_later_body_without_result_is_named_with_both_dates(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[2])
        self.assertEqual(body_freshness.problems(self.root),
                         [f"stale test: a body changed {DAY[2]} after tested {DAY[1]}; "
                          f"add a results file dated {DAY[2]} or later under concepts/a/tests/"])

    def test_only_tracked_regular_files_clear_stale_tests(self):
        cases = list(itertools.product(("regular", "link", "absent"), ("regular", "link", "directory", "missing")))
        for indexed, working in cases:
            name = f'{indexed}-{working}'
            self.repo.concept(name, DAY[1])
            self.repo.write(f'concepts/{name}/body/SKILL.md')
        self.repo.commit(DAY[2])
        for indexed, working in cases:
            path = self.root / f'concepts/{indexed}-{working}/tests/results-{DAY[3]}.md'
            path.parent.mkdir()
            if indexed != 'absent':
                if indexed == 'regular':
                    path.write_text('result')
                else:
                    path.symlink_to('../CONCEPT.md')
                self.repo.git('add', str(path))
                path.unlink()
            if working == 'directory':
                path.mkdir()
            elif working == 'link':
                path.symlink_to('../CONCEPT.md')
            elif working == 'regular':
                path.write_text('result')
        self.assertEqual(self.stale_names(), {
            f'{i}-{w}' for i, w in cases
            if (i, w) != ('regular', 'regular')})

    def test_comparison_table(self):
        """Every body date × evidence case, in one repository and one history walk.

        Invariant: stale iff body day > tested day and the concept's own tests tree holds no
        Markdown results/reading-check file whose filename date is valid and on or after the body day.
        """
        evidence = {
            "absent": (None, False),
            "earlier": ("tests/x-results-{d1}.md", False),
            "equal": ("tests/x-results-{body}.md", True),
            "later": ("tests/x-results-{d3}.md", True),
            "rerun": ("tests/x-results-{body}-rerun.md", True),
            "nested": ("tests/results/{body}.md", True),
            "reading": ("tests/reading-check-{body}.md", True),
            "undated": ("tests/x-results.md", False),
            "malformed": ("tests/x-results-2026-02-30.md", False),
            "scenario": ("tests/pressure-{body}.md", False),
            "not-markdown": ("tests/x-results-{body}.json", False),
            "unrelated": ("unrelated", False),
        }
        self.repo.concept("other", DAY[3])
        self.repo.write("concepts/other/body/SKILL.md")
        expected = set()
        cases = list(itertools.product((1, 2, 3), evidence))
        for body_day, kind in cases:
            name = f"c{body_day}-{kind}"
            self.repo.concept(name, DAY[2])
            path, clears = evidence[kind]
            if kind == "unrelated":
                self.repo.write(f"concepts/other/tests/x-results-{DAY[3]}.md")
            elif path:
                self.repo.write(f"concepts/{name}/" + path.format(d1=DAY[1], d3=DAY[3], body=DAY[body_day]))
            if body_day > 2 and not clears:
                expected.add(name)
        self.repo.commit(DAY[1])
        for body_day in (1, 2, 3):
            for kind in evidence:
                self.repo.write(f"concepts/c{body_day}-{kind}/body/SKILL.md")
            self.repo.commit(DAY[body_day])
        self.assertEqual(self.stale_names(), expected)
        self.assertEqual(len(expected), 7)

    def test_unchanged_body_after_unrelated_commits_is_fresh(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[1])
        self.repo.write("README.md")
        self.repo.write("concepts/a/CONCEPT.md", "changed\n---\n")
        self.repo.commit(DAY[3])
        self.repo.concept("a", DAY[1])
        self.repo.commit(DAY[3])
        self.assertEqual(body_freshness.problems(self.root), [])

    def test_never_tested_and_malformed_dates_are_left_to_the_status_check(self):
        for name, tested in (("n", "never"), ("m", "2026-13-01"), ("x", "soon")):
            self.repo.concept(name, tested)
            self.repo.write(f"concepts/{name}/body/SKILL.md")
        self.repo.commit(DAY[3])
        self.assertEqual(body_freshness.problems(self.root), [])

    def test_body_without_history_has_no_comparison(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.assertEqual(body_freshness.problems(self.root), [])  # no commits at all
        self.repo.write("README.md")
        self.repo.git("add", "README.md")
        self.repo.git("commit", "-q", "-m", "readme", env={"GIT_AUTHOR_DATE": f"{DAY[3]}T12:00:00Z"})
        self.assertEqual(body_freshness.problems(self.root), [])  # untracked body

    def test_non_git_fixture_has_no_comparison(self):
        plain = self.root.parent / "plain"
        (plain / "concepts" / "a" / "body").mkdir(parents=True)
        with patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.root.parent)}):
            self.assertEqual(body_freshness.problems(plain), [])

    def test_shallow_clone_is_a_lookup_error(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[1])
        self.repo.write("README.md")
        self.repo.commit(DAY[2])
        shallow = self.root.parent / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{self.root}", str(shallow)],
                       check=True, capture_output=True, env={**os.environ, **GIT_ENV})
        [problem] = body_freshness.problems(shallow)
        self.assertIn("shallow", problem)

    def test_head_lookup_failure_in_a_git_repo_is_a_lookup_error(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[2])
        real = subprocess.run

        def broken_head(args, **kwargs):
            if "HEAD" in args and "rev-parse" in args:
                return subprocess.CompletedProcess(args, 128, "", "fatal: bad object HEAD")
            return real(args, **kwargs)

        with patch.object(body_freshness.subprocess, "run", broken_head):
            [problem] = body_freshness.problems(self.root)
        self.assertIn("cannot read body history", problem)
        self.assertIn("bad object", problem)

    def test_missing_git_executable_in_a_git_repo_is_a_lookup_error(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[2])

        def no_git(args, **kwargs):
            raise FileNotFoundError(2, "No such file or directory", "git")

        with patch.object(body_freshness.subprocess, "run", no_git):
            [problem] = body_freshness.problems(self.root)
        self.assertIn("cannot read body history", problem)
        self.assertIn("git", problem)

    def test_missing_git_executable_outside_a_repo_has_no_comparison(self):
        plain = self.root.parent / "plain-no-git"
        (plain / "concepts" / "a" / "body").mkdir(parents=True)
        (plain / "concepts" / "a" / "CONCEPT.md").write_text(
            f"---\ntested: {DAY[1]}\n---\n", encoding="utf-8")

        def no_git(args, **kwargs):
            raise FileNotFoundError(2, "No such file or directory", "git")

        with patch.object(body_freshness.subprocess, "run", no_git):
            self.assertEqual(body_freshness.problems(plain), [])

    def test_filename_date_counts_only_as_a_whole_date(self):
        """Invariant: a date in a results/reading-check filename counts iff no digit touches it."""
        for prefix, suffix in itertools.product(["", "-", "_", "0", "x"], ["", "-rerun", "0", "1", "x"]):
            with self.subTest(prefix=prefix, suffix=suffix), tempfile.TemporaryDirectory() as temp:
                tests = Path(temp)
                (tests / f"results{prefix}2026-01-05{suffix}.md").write_text("x\n", encoding="utf-8")
                counted = not prefix[-1:].isdigit() and not suffix[:1].isdigit()
                expected = date(2026, 1, 5) if counted else None
                self.assertEqual(body_freshness._latest_result(tests, set(tests.iterdir())), expected)

    def test_two_digit_suffixed_results_file_does_not_clear_a_body_change(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[2])
        self.repo.write("concepts/a/tests/results-2026-01-050.md")
        self.repo.commit(DAY[3])
        self.assertEqual(self.stale_names(), {"a"})

    def test_git_failure_is_a_lookup_error(self):
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[1])
        real = subprocess.run

        def failing_log(args, **kwargs):
            if "log" in args:
                return subprocess.CompletedProcess(args, 128, "", "fatal: bad object")
            return real(args, **kwargs)

        with patch.object(body_freshness.subprocess, "run", failing_log):
            [problem] = body_freshness.problems(self.root)
        self.assertIn("cannot read body history", problem)
        self.assertIn("bad object", problem)


class CallerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = Repo(self.root)
        (self.root / "concepts").mkdir()
        (self.root / "concepts" / "public-skills.json").write_text(
            json.dumps({"skills": {"bc-a": []}}), encoding="utf-8")
        (self.root / "package.json").write_text(
            json.dumps({"name": "agent-concepts", "version": "1.2.3"}), encoding="utf-8")
        plugin_manifests.write_manifests(self.root)
        (self.root / "CHANGELOG.md").write_text("# Changelog\n\n## [1.2.3] - 2026-11-25\n", encoding="utf-8")
        (self.root / "README.md").write_text(
            "# Readme\n\n## Install\n\npi install npm:agent-concepts\nclaude o/r#v1.2.3\n", encoding="utf-8")
        self.repo.concept("a", DAY[1])
        self.repo.write("concepts/a/body/SKILL.md")
        self.repo.commit(DAY[2])
        terms_dir = tempfile.TemporaryDirectory()
        self.addCleanup(terms_dir.cleanup)
        self.terms = Path(terms_dir.name) / "denylist"
        self.terms.write_text("uniquefixturesecret\n")

    def release(self, args) -> tuple[int, str]:
        output = io.StringIO()
        with patch.dict(os.environ, {"AGENT_CONCEPTS_PERSONAL_TERMS": str(self.terms)}), redirect_stdout(output):
            code = release_check.main(args, self.root)
        return code, output.getvalue()

    def test_release_blocks_with_or_without_tag_and_personal_terms_scan(self):
        for args in ([], ["v1.2.3"], ["--no-personal-terms"], ["--no-personal-terms", "v1.2.3"]):
            with self.subTest(args=args):
                code, output = self.release(args)
                self.assertEqual(code, 1, output)
                self.assertIn("release check: stale test: a body changed 2026-01-02 after tested 2026-01-01", output)
        self.repo.write(f"concepts/a/tests/results-{DAY[2]}.md")
        self.repo.commit(DAY[2])
        for args in ([], ["--no-personal-terms", "v1.2.3"]):
            with self.subTest(cleared=args):
                code, output = self.release(args)
                self.assertEqual(code, 0, output)

    def test_lint_warns_and_uses_the_same_rule(self):
        issues = []
        lint.lint_body_freshness(issues, self.root)
        self.assertEqual([(i.severity, i.message) for i in issues],
                         [("WARN", m) for m in body_freshness.problems(self.root)])
        self.assertEqual(len(issues), 1)

    def test_lint_main_stays_zero_for_this_warning_alone(self):
        with patch.object(lint, "lint_body_freshness",
                          lambda issues, root=None: issues.append(lint.Issue("WARN", "stale test: a"))):
            checks = [n for n in dir(lint) if n.startswith("lint_") and n != "lint_body_freshness"]
            with patch.multiple(lint, **{n: (lambda *a, **k: None) for n in checks}), \
                    patch.object(sys, "argv", ["lint.py"]), redirect_stdout(io.StringIO()) as out:
                self.assertEqual(lint.main(), 0)
        self.assertIn("WARN: stale test: a", out.getvalue())


if __name__ == "__main__":
    unittest.main()
