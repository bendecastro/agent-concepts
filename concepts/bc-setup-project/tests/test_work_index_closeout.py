"""Opt-in closeout and question checks against the canonical work index."""
from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from itertools import product
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import unittest
from unittest import mock

from hypothesis import example, given, settings, strategies as st
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
INDEX = runpy.run_path(str(SCRIPT))
run_index = INDEX["main"]
CONFIG = ".bc-agent/work-index.toml"
SETTINGS = r"""[closeout]
full_gate = "make verify"
tested_markdown = ["docs/tested.md"]
tested_markdown_folders = ["docs/guide"]
ignored_paths = ["logs/flaky-tests.tsv"]
release_paths = ["app/version.json", "helper/version.txt"]
release_subject = 'release: version [0-9]+\.[0-9]+\.[0-9]+'
"""
DAY = "2026-12-08"
CLOSE_NOW = "close it now: later merges will make its review stale"
ACTIVE = "2-active/002-new.md"
APPROVED_REVIEW = re.escape("`Review: approved by <reviewer> at <base>..<commit> <YYYY-MM-DD>`")
NOTES = re.escape(" on an indented line in the step's Notes")
APPROVAL = re.escape("the latest Review: must be an approval")


def item(*notes: str) -> str:
    lines = ["# Test item", "", "Why: Test closeout.", "Blocked by: nothing", "", "## Steps", "",
             "- [x] Build it.", "  Notes:"]
    return "\n".join(lines + [f"  {note}" for note in notes] + ["", "## Outcome", "", "Work finished.", ""])


class TestCloseoutEvidence(unittest.TestCase):
    @pytest.fixture(autouse=True)
    def history(self, tmp_path, monkeypatch):
        monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
        monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "gitconfig"))
        self.root = tmp_path / "repo"
        self.root.mkdir()
        self.work = self.root / "work"
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Fixture")
        self.write("work/README.md", f"{INDEX['START']}\n{INDEX['END']}\n")
        self.write("work/0-ideas.md", "# Ideas\n")
        self.write("src/app.ts", "one\n")
        self.write("docs/notes.md", "notes\n")
        self.write("work/3-done/2026-12/001-old.md", item("Review: approved by someone 2026-12-01",
                                                              "Gate: pass check:quick at abcdef1 2026-12-01"))
        self.first = self.commit("start")
        self.write(CONFIG, SETTINGS)
        self.base = self.commit("enable the closeout check")

    def git(self, *args: str, cwd: Path | None = None) -> str:
        return subprocess.run(["git", *args], cwd=cwd or self.root, check=True, capture_output=True, text=True).stdout.strip()

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def stage(self) -> None:
        with redirect_stderr(StringIO()) as stderr:
            self.assertEqual(run_index([str(self.work)]), 0, stderr.getvalue())
        self.git("add", "-A")

    def commit(self, message: str) -> str:
        self.stage()
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def code(self, text: str, rel: str = "src/app.ts") -> str:
        self.write(rel, text)
        return self.commit(f"code {text.strip()}")

    def open_item(self, name: str = "002-new") -> None:
        self.write(f"work/2-active/{name}.md", item().replace("- [x]", "- [ ]", 1))
        self.commit(f"start {name}")

    def close(self, name: str, *notes: str, commit: bool = True, archive: str = "3-done/2026-12") -> None:
        (self.root / f"work/2-active/{name}.md").write_text(item(*notes))
        self.stage()
        self.git("mv", f"work/2-active/{name}.md", f"work/{archive}/{name}.md")
        if commit:
            self.commit(f"close {name}")
        else:
            self.stage()

    def check(self, *flags: str) -> tuple[int, str]:
        with redirect_stderr(StringIO()) as stderr:
            code = run_index(["--check", *flags, str(self.work)])
        return code, stderr.getvalue()

    def json_warnings(self, *flags: str) -> list[dict]:
        with redirect_stdout(StringIO()) as stdout:
            self.assertEqual(run_index(["--json", *flags, str(self.work)]), 0)
        return json.loads(stdout.getvalue())["warnings"]

    def assertCloseNow(self, expected: bool, *flags: str) -> None:
        code, stderr = self.check(*flags)
        self.assertEqual(code, 0, stderr)
        self.assertEqual(stderr.splitlines().count(f"work-index: warning: {ACTIVE} {CLOSE_NOW}"), int(expected), stderr)
        self.assertEqual([w for w in self.json_warnings(*flags) if w["message"] == CLOSE_NOW],
                         [{"path": ACTIVE, "message": CLOSE_NOW, "severity": "warning"}] if expected else [])

    def assertPasses(self) -> None:
        code, stderr = self.check()
        self.assertEqual((code, stderr), (0, ""))

    def assertRejects(self, *patterns: str) -> str:
        code, stderr = self.check()
        self.assertEqual(code, 1, stderr)
        for pattern in patterns:
            self.assertRegex(stderr, pattern)
        return stderr

    def evidence(self, review_end: str, gate: str) -> tuple[str, str]:
        return (f"Review: approved by reviewer at {self.base[:10]}..{review_end[:10]} {DAY}",
                f"Gate: pass make verify at {gate[:10]} {DAY}")

    def fixed_findings(self, enabled=True):
        if enabled:
            self.write(CONFIG, SETTINGS + "accept_fixed_findings = true\n")
        self.open_item()
        rejected = self.code("two\n")
        fixed = self.code("three\n")
        review, gate = self.evidence(fixed, fixed)
        return (self.evidence(rejected, rejected)[0].replace("approved", "changes requested"),
                review.replace("approved by reviewer", "findings fixed by builder"), gate)

    def test_fixed_findings_require_opt_in_and_prior_blocker(self):
        blocked, fixed, gate = self.fixed_findings()
        for enabled in (False, True):
            self.write(CONFIG, SETTINGS + f"accept_fixed_findings = {str(enabled).lower()}\n")
            for previous in ([], [blocked], [blocked.replace("changes requested", "approved")]):
                with self.subTest(enabled=enabled, previous=previous):
                    self.write(f"work/{ACTIVE}", item(*previous, fixed, gate))
                    self.stage()
                    self.assertCloseNow(enabled and previous == [blocked])

    def test_fixed_findings_default_off(self):
        self.close("002-new", *self.fixed_findings(enabled=False))
        self.assertRejects("latest Review: line is not an approval")

    def empty_fixed_range(self, enabled):
        """A latest record whose range holds no change, on an item that did change code."""
        _, fixed, _ = self.fixed_findings(enabled=enabled)
        end = fixed.split("..")[1].split()[0]
        self.close("002-new", f"Review: findings fixed by builder at {end}..{end} {DAY}")

    def test_fixed_findings_empty_range_default_off(self):
        self.empty_fixed_range(enabled=False)
        self.assertRejects("latest Review: line is not an approval")

    def test_fixed_findings_empty_range_needs_first_review(self):
        self.empty_fixed_range(enabled=True)
        self.assertRejects("missing first review")

    def test_fixed_findings_full_gate(self):
        notes = self.fixed_findings()
        self.write(f"work/{ACTIVE}", item(*notes))
        self.stage()
        self.assertCloseNow(True)
        self.close("002-new", *notes)
        self.assertPasses()

    def test_fixed_findings_need_first_review_on_same_step(self):
        blocked, fixed, gate = self.fixed_findings()
        self.close("002-new", blocked + "\n- [x] Other step.\n  Notes:", fixed, gate)
        self.assertRejects("missing first review")

    def test_fixed_findings_stale(self):
        blocked, fixed, _ = self.fixed_findings()
        end = self.code("four\n")
        self.close("002-new", blocked, fixed, self.evidence(end, end)[1])
        self.assertRejects("review is stale")

    def test_fixed_findings_need_gate(self):
        blocked, fixed, _ = self.fixed_findings()
        self.close("002-new", blocked, fixed)
        stderr = self.assertRejects("has no Gate:")
        self.assertNotIn("malformed", stderr)

    def test_fixed_findings_boolean_only(self):
        self.write(CONFIG, SETTINGS + "accept_fixed_findings = 1\n")
        self.assertRejects("closeout.accept_fixed_findings must be a boolean")

    def test_gate_covered_active_item_warns_in_check_and_json(self) -> None:
        reviewed = self.code("two\n")
        gated = self.code("three\n")
        review, gate = self.evidence(reviewed, gated)
        self.write(f"work/{ACTIVE}", item(review))
        self.write("work/4-dropped/2026-12/003-gate.md", item(gate))
        self.stage()
        self.assertCloseNow(True)

    @settings(deadline=None, max_examples=24)
    @given(checked=st.lists(st.booleans(), max_size=4), gate_kind=st.sampled_from(["full", "quick", "failed", "older", "changes", "plain"]))
    @example(checked=[], gate_kind="full")
    @example(checked=[False], gate_kind="full")
    @example(checked=[], gate_kind="older")
    @example(checked=[], gate_kind="changes")
    @example(checked=[], gate_kind="plain")
    def test_close_now_requires_all_steps_and_full_gate_covering_latest_review(self, checked, gate_kind) -> None:
        latest, gate = self.evidence(self.base, self.base)
        earlier = f"Review: approved by reviewer at {self.first[:10]}..{self.first[:10]} 2026-12-07"
        gate = {"full": gate, "quick": gate.replace("make verify", "make quick"),
                "failed": gate.replace("pass", "fail"), "older": gate.replace(self.base[:10], self.first[:10]),
                "changes": gate, "plain": gate}[gate_kind]
        if gate_kind == "changes":
            latest = latest.replace("approved", "changes requested")
        if gate_kind == "plain":
            latest = re.sub(r" at [0-9a-f]+\.\.[0-9a-f]+", "", latest)
        extra = "".join(f"- [{'x' if tick else ' '}] Additional step {i}.\n" for i, tick in enumerate(checked))
        self.write(f"work/{ACTIVE}", item(latest, earlier, gate).replace("## Outcome", extra + "\n## Outcome"))
        self.stage()
        self.assertCloseNow(all(checked) and gate_kind == "full")

    def test_close_now_reads_gated_history_once_for_all_items(self) -> None:
        covered, gates = [], []
        for n in range(4):
            covered.append(self.code(f"reviewed {n}\n"))
            gates.append(self.code(f"gated {n}\n"))
            if n == 2:  # the last pair sits on its own branch, so no single gate covers every item
                self.git("checkout", "-q", "-b", "side", self.base)
        self.git("checkout", "-q", "main")
        late = self.code("after every gate\n")
        for n, tip in enumerate([*covered, late], start=2):
            self.write(f"work/2-active/{n:03}-item.md", item(self.evidence(tip, tip)[0]))
        self.write("work/4-dropped/2026-12/010-gates.md", item(*[self.evidence(g, g)[1] for g in [*gates, "f" * 40]]))
        self.stage()
        calls, run = [], subprocess.run
        with mock.patch.object(subprocess, "run", side_effect=lambda args, **kw: calls.append(args) or run(args, **kw)):
            warned = [w["path"] for w in self.json_warnings() if w["message"] == CLOSE_NOW]
        self.assertEqual(warned, [f"2-active/{n:03}-item.md" for n in range(2, 6)])
        self.assertEqual(sum("merge-base" in call or "rev-list" in call for call in calls), 1)

    def test_close_now_still_warns_when_older_history_is_unreadable(self) -> None:
        # Later dates keep git's ancestor check from reading as far back as the missing commit.
        with mock.patch.dict(os.environ, GIT_COMMITTER_DATE="2030-01-01T00:00:00Z"):
            reviewed = self.code("reviewed\n")
        with mock.patch.dict(os.environ, GIT_COMMITTER_DATE="2030-01-02T00:00:00Z"):
            gated = self.code("gated\n")
        self.write(f"work/{ACTIVE}", item(*self.evidence(reviewed, gated)))
        self.stage()
        (self.root / ".git/objects" / self.first[:2] / self.first[2:]).unlink()
        self.assertEqual([w["path"] for w in self.json_warnings() if w["message"] == CLOSE_NOW], [ACTIVE])

    def test_unavailable_ancestry_is_nonfatal_for_advisory_probes(self) -> None:
        self.write(CONFIG, SETTINGS + f'boundary_commit = "{self.base}"\n')
        run = subprocess.run

        def unavailable(args, **kwargs):
            if "rev-list" in args or "merge-base" in args:
                return subprocess.CompletedProcess(args, 128, "", "history unavailable")
            return run(args, **kwargs)

        with mock.patch.object(subprocess, "run", unavailable):
            code, stderr = self.check()
            self.assertEqual(code, 0, stderr)
            self.assertIn("closeout evidence check skipped", stderr)
            self.write(f"work/{ACTIVE}", item(*self.evidence(self.first, self.base)))
            self.stage()
            self.assertCloseNow(False)

    def test_close_now_requires_closeout_policy(self) -> None:
        review, gate = self.evidence(self.base, self.base)
        self.write(f"work/{ACTIVE}", item(review, gate))
        (self.root / CONFIG).unlink()
        self.stage()
        self.assertCloseNow(False)

    def test_no_history_disables_close_now_without_calling_git(self) -> None:
        review, gate = self.evidence(self.base, self.base)
        self.write(f"work/{ACTIVE}", item(review, gate))
        self.stage()
        with mock.patch.object(subprocess, "run", side_effect=AssertionError("--no-history launched a subprocess")):
            self.assertCloseNow(False, "--no-history")
            self.assertIn("closeout evidence check skipped", self.check("--no-history")[1])

    # Accepted closeouts

    def test_valid_committed_closeout(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final))
        self.assertPasses()

    def test_only_flaky_test_ledger_tsv_preserves_closeout_evidence(self) -> None:
        self.open_item()
        other_tsv = "logs/other.tsv"
        self.write("src/app.ts", "two\n")
        self.write("logs/flaky-tests.tsv", "earlier\tentry\n")
        self.write(other_tsv, "reviewed\tentry\n")
        final = self.commit("reviewed and gated changes")
        evidence = self.evidence(final, final)

        self.write("logs/flaky-tests.tsv", "earlier\tentry\nnew\tentry\n")
        self.commit("record the flaky test after the gate")
        self.close("002-new", *evidence)
        self.assertPasses()

        self.open_item("003-new")
        self.write(other_tsv, "changed\tentry\n")
        self.commit("change a different TSV after the gate")
        self.close("003-new", *evidence)
        self.assertRejects(r"003-new.*review is stale: logs/other\.tsv",
                           r"003-new.*gate is stale: logs/other\.tsv")

    def test_review_and_gate_survive_release_only_drift(self) -> None:
        self.open_item()
        manifest = "app/version.json"
        reviewed = self.code("1.2.2", manifest)
        self.write(manifest, "1.2.3")
        self.commit("release: version 1.2.3")
        self.close("002-new", *self.evidence(reviewed, reviewed), commit=False)
        self.assertPasses()
        self.commit("close after release")
        self.code("later change", manifest)
        self.assertPasses()

    def test_release_drift_requires_every_touch_to_qualify(self) -> None:
        self.open_item()
        manifest = "app/version.json"
        release = "release: version 1.2.3"
        self.write(manifest, "1.2.2")
        reviewed = self.commit(release)
        for history in (
            (release, release), (release, "edit"), ("edit", release), ("edit", "edit"),
            (release + " draft",), ("draft " + release,), ("extra path",), ("merge",), ("disabled",),
        ):
            with self.subTest(history=history):
                self.git("checkout", "-qf", "--detach", reviewed)
                for n, change in enumerate(history):
                    if change == "disabled":
                        self.write(CONFIG, SETTINGS.split("release_paths")[0])
                        self.commit("disable release exception")
                    if change == "extra path":
                        self.write("docs/notes.md", "outside release paths")
                    self.write(manifest, f"1.2.{3 + n}")
                    final = self.commit(release if change in ("extra path", "merge", "disabled") else change)
                    if change == "merge":
                        self.git("checkout", "-qf", "--detach", reviewed)
                        self.git("merge", "--no-ff", "-m", release, final)
                        final = self.git("rev-parse", "HEAD")
                self.close("002-new", *self.evidence(reviewed, final), commit=False)
                if history == (release, release):
                    self.assertPasses()
                else:
                    stderr = self.assertRejects(r"review is stale: app/version\.json")
                    self.assertNotIn("gate is stale", stderr)
                self.write("work/3-done/2026-12/002-new.md", item(*self.evidence(reviewed, reviewed)))
                self.commit("close with earlier gate")
                if history == (release, release):
                    self.assertPasses()
                else:
                    self.assertRejects(r"review is stale: app/version\.json", r"gate is stale: .*app/version\.json")

    def test_release_drift_is_filtered_per_reviewed_path(self) -> None:
        self.open_item()
        self.open_item("003-other")
        self.write("app/version.json", "1.2.2")
        reviewed = self.code("1.2.2", "helper/version.txt")
        gated = self.code("ordinary edit", "helper/version.txt")
        self.write("app/version.json", "1.2.3")
        self.write("helper/version.txt", "1.2.3")
        final = self.commit("release: version 1.2.3")
        self.close("003-other", *self.evidence(final, final))
        self.close("002-new", *self.evidence(reviewed, gated))
        stderr = self.assertRejects(r"002-new.*review is stale: helper/version\.txt changed")
        self.assertNotIn("gate is stale", stderr)
        self.assertNotIn("003-other", stderr)

    def test_release_alone_still_needs_closeout_evidence(self) -> None:
        self.open_item()
        self.write("app/version.json", "1.2.3")
        self.commit("release: version 1.2.3")
        self.close("002-new", f"Base: {self.base[:10]}")
        self.assertRejects(r"app/version\.json.*no Review:", r"app/version\.json.*no Gate:")

    def test_gate_accepts_configured_release_only_version_bump(self) -> None:
        self.open_item()
        manifests = {"app/version.json": '{"version": "%s"}\n', "helper/version.txt": "%s\n"}
        for path, template in manifests.items():
            self.write(path, template % "1.2.2")
        base = self.commit("initial versions")
        reviewed = self.code("two\n")
        for path, template in manifests.items():
            self.write(path, template % "1.2.3")
        self.commit("release: version 1.2.3")
        self.close("002-new", f"Review: approved by reviewer at {base[:10]}..{reviewed[:10]} {DAY}",
                   f"Gate: pass make verify at {reviewed[:10]} {DAY}")
        self.assertPasses()

    def test_gate_stays_stale_when_non_release_commit_touches_version_file(self) -> None:
        self.open_item()
        manifest = "app/version.json"
        base = self.code('{"version": "1.2.2"}\n', manifest)
        gated = self.code("two\n")
        for subject, extra_file, later_edit in (
            ("release: version 1.2.3 (draft)", False, False),
            ("release: version 1.2.3", True, False),
            ("release: version 1.2.3", False, True),
        ):
            with self.subTest(subject=subject, extra_file=extra_file, later_edit=later_edit):
                self.git("reset", "--hard", gated)
                self.write(manifest, '{"version": "1.2.3"}\n')
                if extra_file:
                    self.write("docs/notes.md", "another path outside the release\n")
                self.commit(subject)
                if later_edit:
                    self.code('{"version": "1.2.3", "private": true}\n', manifest)
                self.close("002-new", f"Review: approved by reviewer at {base[:10]}..{gated[:10]} {DAY}",
                           f"Gate: pass make verify at {gated[:10]} {DAY}")
                self.assertRejects(r"002-new.*gate is stale: app/version\.json")

    def test_gate_with_its_tree(self) -> None:
        self.open_item()
        final = self.code("two\n")
        tree = self.git("rev-parse", f"{final}^{{tree}}")
        review, _ = self.evidence(final, final)
        self.close("002-new", review, f"Gate: pass make verify at {final[:10]} (tree {tree[:10]}) {DAY}")
        self.assertPasses()

    def test_wrong_tree_is_rejected(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, _ = self.evidence(final, final)
        self.close("002-new", review, f"Gate: pass make verify at {final[:10]} (tree {self.base[:10]}) {DAY}")
        self.assertRejects(r"002-new.*tree")

    def test_valid_pending_closeout(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final), commit=False)
        self.assertPasses()

    def test_pending_closeout_with_uncommitted_code_is_rejected(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final), commit=False)
        self.write("src/app.ts", "three\n")
        self.assertRejects(r"002-new.*uncommitted.*src/app\.ts")

    def test_prose_after_gate_keeps_coverage(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.write("docs/notes.md", "more notes\n")
        self.commit("prose")
        self.close("002-new", *self.evidence(final, final))
        self.assertPasses()

    def test_batched_closeout_reports_each_item(self) -> None:
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("two\n")
        final = self.code("three\n", "src/other.ts")
        (self.root / "work/2-active/002-a.md").write_text(item(*self.evidence(first, final)))
        (self.root / "work/2-active/003-b.md").write_text(item(
            f"Review: approved by reviewer at {first[:10]}..{final[:10]} {DAY}", f"Gate: pass make verify at {first[:10]} {DAY}"))
        self.stage()
        self.git("mv", "work/2-active/002-a.md", "work/3-done/2026-12/002-a.md")
        self.git("mv", "work/2-active/003-b.md", "work/3-done/2026-12/003-b.md")
        self.commit("close both")
        stderr = self.assertRejects(r"003-b.*Gate: pass make verify at")
        self.assertNotIn("002-a", stderr)

    def approval(self, base, end):
        return f"Review: approved by reviewer at {base}..{end} {DAY}"

    def test_late_approval_needs_gate_exactly_for_linked_code(self):
        for tick, earlier, prose, gated in product((False, True), repeat=4):
            self.git("checkout", "-qf", "--detach", self.base)
            self.open_item()
            if tick:
                self.write(f"work/{ACTIVE}", item())
            landed = self.code("implemented")
            end = self.code("prose", "docs/notes.md") if prose else landed
            notes = [self.approval(landed, end)]
            if earlier:
                notes.insert(0, self.approval(self.base, landed))
            if gated:
                notes.append(self.evidence(end, end)[1])
            self.close("002-new", *notes, commit=False)
            for archived in (False, True):
                if archived:
                    self.commit("archive")
                with self.subTest(case=(tick, earlier, prose, gated, archived)):
                    if (tick or earlier) and not gated:
                        self.assertRejects(r"002-new.*src/app.ts.*no Gate:")
                    else:
                        self.assertPasses()

    def test_only_a_pre_rollout_close_exempts_linked_history(self):
        archive = "work/3-done/2026-12/002-new.md"
        settings = SETTINGS.replace("ignored_paths = [", f'ignored_paths = ["{CONFIG}", ')
        for tick, prior in product((False, True), ("failed", "passed", "exempt")):
            exempt = prior == "exempt"
            self.git("checkout", "-qf", "--detach", self.base)
            self.open_item()
            if tick:
                self.write(f"work/{ACTIVE}", item())
            linked = self.code("old")
            earlier = [] if tick else [self.approval(self.base, linked)]
            self.write(CONFIG, settings + f'boundary_commit = "{linked}"\n')
            rollout = self.commit("roll out after implementation")
            self.close("002-new", *earlier, self.approval(rollout, rollout))
            self.assertRejects("002-new.*src/app.ts.*no Gate:")
            if prior == "passed":
                self.write(archive, item(*earlier, self.approval(rollout, rollout), self.evidence(rollout, rollout)[1]))
                self.commit("correct evidence before reopening")
                self.assertPasses()
            closed = self.git("rev-parse", "HEAD")
            if exempt:
                self.write(CONFIG, settings + f'boundary_commit = "{closed}"\n')
            self.git("mv", archive, f"work/{ACTIVE}")
            reopened = self.commit("reopen")
            self.close("002-new", *earlier, self.approval(reopened, reopened), commit=False)
            for archived in (False, True):
                if archived:
                    self.commit("close again")
                with self.subTest(tick=tick, prior=prior, archived=archived):
                    if exempt:
                        self.assertPasses()
                    else:
                        self.assertRejects("002-new.*src/app.ts.*no Gate:")
            if exempt:
                self.git("mv", archive, f"work/{ACTIVE}")
                self.open_item()
                if tick:
                    self.write(f"work/{ACTIVE}", item())
                new = self.code("new", "src/new.ts")
                spanning = [] if tick else [self.approval(self.base, new)]
                self.close("002-new", *spanning, self.approval(new, new))
                with self.subTest(new=tick):
                    error = self.assertRejects("002-new.*src/new.ts.*no Gate:")
                    self.assertNotIn("src/app.ts", error)
                self.git("mv", archive, f"work/{ACTIVE}")
                self.git("rm", "src/new.ts")
                restored = self.commit("restore exempt tree")
                self.close("002-new", *spanning, self.approval(restored, restored))
                with self.subTest(restored=tick):
                    self.assertPasses()

    def test_repeated_step_ticks_link_their_own_landing_but_insertions_do_not(self):
        for origin, position, inserted in product(("direct", "branch", "merge"), (0, 1), (False, True)):
            self.git("checkout", "-qf", "--detach", self.base)
            steps = ["- [ ] Build it."] * (1 if inserted else 2)
            self.write(f"work/{ACTIVE}", item().replace("- [x] Build it.", "\n".join(steps)))
            start = self.commit("start")
            if not inserted:
                steps.pop(position)
            steps.insert(position, "- [X] Build it. Notes: landed")
            plan = item().replace("- [x] Build it.", "\n".join(steps))
            if origin != "merge":
                self.write(f"work/{ACTIVE}", plan)
            landed = self.code("implemented")
            if origin != "direct":
                self.git("checkout", "-q", "--detach", start)
                self.git("merge", "-q", "--no-ff", "--no-commit", landed)
                self.write(f"work/{ACTIVE}", plan)
                self.code("merge only", "src/merge.ts")
            self.write(f"work/{ACTIVE}", plan.replace("[ ]", "[x]"))
            end = self.commit("finish with prose")
            self.close("002-new", self.approval(end, end))
            with self.subTest(origin=origin, position=position, inserted=inserted):
                if inserted:
                    self.assertPasses()
                else:
                    paths = "src/app.ts, src/merge.ts" if origin == "merge" else "src/app.ts"
                    self.assertRejects(rf"002-new.*\({paths}\).*no Gate:")

    def test_merge_attributes_the_tick_landing_not_its_neighbors(self):
        for origin in ("branch", "merge"):
            self.git("checkout", "-qf", "--detach", self.base)
            self.open_item()
            start = self.git("rev-parse", "HEAD")
            self.git("switch", "-qc", origin)
            self.code("adjacent", "src/other.ts")
            plan = "work/1-ready/002-new/plan.md"
            if origin == "branch":
                (self.work / ACTIVE).unlink()
                self.write(plan, item().replace("[x] Build it.", "[X] Build it. Notes: ready"))
            self.code("mixed", "docs/tested.md")
            self.git("checkout", "-q", "--detach", start)
            self.git("merge", "-q", "--no-ff", "--no-commit", origin)
            if origin == "merge":
                self.write(f"work/{ACTIVE}", item())
            merged = self.commit("merge")
            if origin == "branch":
                (self.work / ACTIVE).parent.mkdir(exist_ok=True)
                self.git("mv", plan, f"work/{ACTIVE}")
                (self.root / plan).parent.rmdir()
            self.close("002-new", f"Base: {merged}")
            paths = "docs/tested.md" + (", src/other.ts" if origin == "merge" else "")
            self.assertRejects(rf"002-new.*\({paths}\).*no Review:", rf"002-new.*\({paths}\).*no Gate:")

    def test_retention_uses_earliest_start_per_path_across_ticks(self):
        self.open_item()
        self.write(f"work/{ACTIVE}", item().replace("  Notes:", "- [ ] Finish."))
        self.write("logs/flaky-tests.tsv", "ignored")
        self.write("docs/guide/sub/prose.md", "ignored")
        self.write("docs/guide/test.md", "tested")
        self.code("temporary")
        self.write(f"work/{ACTIVE}", item().replace("  Notes:", "- [x] Finish."))
        end = self.code("one\n")
        self.close("002-new", self.approval(end, end), commit=False)
        self.assertRejects(r"002-new.*\(docs/guide/test.md\).*no Gate:")
        self.git("mv", "work/3-done/2026-12/002-new.md", f"work/{ACTIVE}")
        self.git("rm", "docs/guide/test.md")
        restored = self.commit("restore tested Markdown too")
        self.close("002-new", self.approval(restored, restored))
        self.assertPasses()

    def test_unreadable_link_history_is_not_an_empty_diff(self):
        self.open_item()
        end = self.code("implemented")
        self.close("002-new", self.approval(self.base, end), self.approval(end, end), commit=False)
        run = subprocess.run
        for command in ("merge-base", "log", "diff", "ls-tree", "archive log"):
            def fail_read(args, **kwargs):
                if command == "archive log":
                    matches = "log" in args and any(arg.endswith("/3-done") for arg in args)
                elif command == "log":
                    matches = command in args and any("002-new" in arg for arg in args)
                else:
                    matches = command in args and (command == "ls-tree" or self.base in args and end in args)
                if matches:
                    return subprocess.CompletedProcess(args, 128, "", "history unavailable")
                return run(args, **kwargs)

            with self.subTest(command=command), mock.patch.object(subprocess, "run", fail_read):
                self.assertRejects("cannot read git")

    def test_batch_late_review_still_needs_own_current_full_gate(self):
        self.open_item("003-other")
        blocked, _, _ = self.fixed_findings()
        first = self.git("rev-parse", "HEAD")
        end = self.code("other", "src/unrelated.ts")
        latest = self.approval(end, end)
        fixed = latest.replace("approved", "findings fixed")
        gate = self.evidence(end, end)[1]
        fail = gate.replace("pass", "fail")
        stale = self.evidence(first, first)[1]
        self.close("003-other", *self.evidence(end, end), commit=False)
        self.close("002-new", commit=False)
        cases = [
            ([fixed], "no Gate:"),
            ([fixed, gate], ""),
            ([latest.replace("approved", "changes requested"), gate], "not an approval"),
            ([latest, stale], "gate is stale: src/unrelated.ts"),
            ([latest, gate, stale.replace(DAY, "2026-12-07")], ""),
            ([latest, gate, gate.replace("verify", "quick")], "not a passing full gate"),
            ([latest, fail, gate], "conflicting records"),
            ([latest, gate, fail], "not a passing full gate"),
            ([latest, gate.replace(end[:10], "deadbee")], "does not resolve"),
            ([latest, gate.replace(DAY, f"(tree deadbee) {DAY}")], "is not the tree"),
        ]
        wrong = []
        for notes, reason in cases:
            self.write("work/3-done/2026-12/002-new.md", item(blocked, *notes))
            status, error = self.check()
            if status != bool(reason) or reason not in error or "003-other" in error:
                wrong.append((notes, reason, error))
        self.assertEqual(wrong, [])

    def test_committed_corrections_change_review_links_but_not_ticks_or_endpoint(self):
        self.git("switch", "-qc", "side")
        side = self.code("side")
        self.git("switch", "-q", "main")
        self.open_item()
        self.open_item("003-tick")
        self.write(f"work/{ACTIVE}", item().replace("[x]", "[ ]") + "- [ ] Outside Steps.\n")
        self.commit("add an outcome checklist")
        self.write("work/2-active/003-tick.md", item())
        self.write(f"work/{ACTIVE}", item().replace("[x] Build it.", "[ ] Build it. Notes: updated\n- [x] Added.")
                   + "- [x] Outside Steps.\n")
        landed = self.code("implemented")
        end = self.code("prose", "docs/notes.md")
        latest = self.approval(landed, end)
        earlier = self.approval(self.base, landed).replace("approved", "changes requested").replace(DAY, "2026-12-07")
        self.close("002-new", latest, commit=False)
        self.close("003-tick", earlier, latest, self.evidence(end, end)[1])
        later = self.code("one\n")
        folder = "work/3-done/2026-12"
        invalid = [self.approval(self.base, side), self.approval(landed, self.base), self.approval(self.base, later),
                   self.approval("deadbee", landed), f"Review: approved by user {DAY}"]
        actual = []

        def observe():
            for cold in (False, True):
                if cold:
                    self.cache_file().unlink(missing_ok=True)
                status, error = self.check()
                if status and self.cache_file().exists():
                    self.assertNotRegex(self.cache_file().read_text(), "002-new|003-tick")
                actual.append((status, re.findall(r"(00[23]-\w+).*src/app.ts.*no Gate:", error)))

        observe()
        self.write(f"{folder}/002-new.md", item(latest, "\n- [x] Earlier step.\n  Notes:", earlier))
        observe()  # uncommitted
        self.commit("add a blocking range on another step")
        observe()
        self.write(f"{folder}/002-new.md", item(*invalid, latest))
        self.commit("remove attribution")
        observe()
        self.write(f"{folder}/003-tick.md", item(latest))
        self.commit("remove tick item's review link and gate")
        observe()
        self.assertEqual(actual, [(0, [])] * 4 + [(1, ["002-new"])] * 2 + [(0, [])] * 2 + [(1, ["003-tick"])] * 2)

    def test_incomparable_review_starts_survive_a_side_close_outside_rollout_history(self):
        self.open_item()
        self.git("switch", "-qc", "side")
        alternate = self.code("side")
        self.git("rm", "src/app.ts")
        deleted = self.commit("side deletion")
        self.close("002-new", f"Base: {deleted}")
        (self.work / ACTIVE).parent.mkdir(exist_ok=True)
        self.git("mv", "work/3-done/2026-12/002-new.md", f"work/{ACTIVE}")
        self.commit("reopen on side")
        self.git("switch", "-q", "main")
        start = self.commit("main only")
        self.git("rm", "src/app.ts")
        removed = self.commit("main deletion")
        self.code("one\n")
        self.git("merge", "-q", "-s", "ours", "-m", "keep main restoration", "side")
        end = self.git("rev-parse", "HEAD")
        self.close("002-new", self.approval(start, removed), self.approval(alternate, deleted),
                   self.approval(end, end))
        self.assertRejects(r"002-new.*\(src/app.ts\).*no Gate:")

    def assertColdWarm(self, stale_item=None):
        warm = self.check()
        self.cache_file().unlink(missing_ok=True)
        self.assertEqual(self.check(), warm)
        if stale_item:
            self.assertRegex(warm[1], rf"{stale_item}.*review is stale")
        else:
            self.assertEqual(warm, (0, ""))

    def test_sibling_membership_and_corrections(self):
        for a, b in (("002-a", "003-b"), ("003-a", "002-b")):
            with self.subTest(a=a):
                self.git("checkout", "-qf", "--detach", self.base)
                self.open_item(a)
                self.open_item(b)
                first = self.code("A")
                last = self.code("B")
                review, gate = self.evidence(first, last)
                valid = self.approval(first, last)
                archive = f"work/3-done/2026-12/{b}.md"
                active = f"work/2-active/{b}.md"
                self.close(a, review, gate, commit=False)
                self.close(b, valid, gate, commit=False)
                for state, path in (("pending", archive), ("archived", archive),
                                    ("reopened", active), ("reclosed", archive)):
                    if state == "reopened":
                        self.git("mv", archive, active)
                    elif state == "reclosed":
                        self.git("mv", active, archive)
                    if state != "pending":
                        self.commit(state)
                    for record in (valid, "", "Review: broken", f"Review: approved by reviewer {DAY}", valid):
                        with self.subTest(state=state, record=record):
                            self.write(path, item(record, gate))
                            if state != "pending":
                                self.commit("correct evidence")
                            credit = state in ("pending", "archived") and record == valid
                            self.assertColdWarm(None if credit else a)

    def test_sibling_release_composition(self):
        self.open_item("002-a")
        self.open_item("003-b")
        path = "app/version.json"
        first = self.code("A", path)
        for order in ("R", "CR", "RC", "UR", "RU"):
            with self.subTest(order=order):
                self.git("checkout", "-qf", "--detach", first)
                previous = first
                for change in order:
                    self.write(path, change)
                    last = self.commit("release: version 1.2.3" if change == "R" else "edit")
                    if change == "C":
                        approval = self.approval(previous, last)
                    previous = last
                self.close("002-a", *self.evidence(first, first), commit=False)
                if "C" in order:
                    self.close("003-b", approval, self.evidence(last, last)[1], commit=False)
                self.commit("archive")
                cold = self.check()
                self.assertEqual(self.check(), cold)
                self.assertEqual("002-a.md" in cold[1], order != "R", cold)
                self.assertEqual("gate is stale" in cold[1], order != "R", cold)
                self.assertEqual("review is stale" in cold[1], "U" in order, cold)

    def test_sibling_fixed_findings(self):
        self.open_item("003-b")
        blocked, fixed, gate = self.fixed_findings()
        first = blocked.replace("changes requested", "approved")
        self.close("003-b", first, gate, commit=False)
        self.close("002-new", blocked, fixed, gate, commit=False)
        self.assertPasses()

    def test_sibling_step_ranges(self):
        for name in ("002-a", "003-b", "004-c"):
            self.open_item(name)
        first = self.code("A")
        middle = self.code("B")
        last = self.code("C")
        other = self.code("other", "src/other.ts")
        review, gate = self.evidence(first, other)
        valid = self.approval(first, middle)
        unrelated = self.approval(last, other)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", valid, gate, commit=False)
        self.close("004-c", self.approval(middle, last), gate, commit=False)
        path = "work/3-done/2026-12/003-b.md"
        for case, records in {
            "first step": [valid],
            "rewritten": [unrelated, valid],
            "superseded": [valid, unrelated],
            "rejected": [valid, f"Review: changes requested by reviewer {DAY}"],
            "conflict": [valid.replace("approved", "changes requested"), valid],
            "malformed": [valid, "Review: broken"],
            "unresolved": [self.approval(first, "deadbee")],
            "gap": [self.approval(middle, last)],
            "shared endpoint": [self.approval(middle, middle)],
            "missing": [],
        }.items():
            with self.subTest(case=case):
                self.write(path, item(*records, "\n- [x] Later step.\n  Notes:", unrelated, gate))
                self.assertColdWarm(None if case in ("first step", "rewritten") else "002-a")

    def test_sibling_correction_cannot_extend_archive_endpoint(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        last = self.code("B")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(first, last), gate)
        self.assertColdWarm()
        later = self.code("after archive")
        self.write("work/3-done/2026-12/003-b.md", item(self.approval(first, later), gate))
        self.assertColdWarm()  # An uncommitted correction is not archived evidence.
        self.commit("replace endpoint")
        self.assertColdWarm("002-a")
        self.write("work/3-done/2026-12/002-a.md", item(*self.evidence(last, last)))
        self.commit("A has its own integration review")
        self.assertNotIn("002-a", self.assertRejects("003-b.*not reachable"))

    def test_sibling_cannot_supply_own_review(self):
        self.open_item("002-a")
        self.open_item("003-b")
        last = self.code("both")
        review, gate = self.evidence(last, last)
        self.close("002-a", f"Base: {self.base}", gate, commit=False)
        self.close("003-b", review, gate, commit=False)
        self.assertRejects("002-a.*no Review:")
        self.write("work/3-done/2026-12/002-a.md", item("Review: broken", gate))
        self.assertRejects("002-a.*malformed Review:")

    def test_single_item_reverted_to_base_needs_no_code_evidence(self):
        self.open_item()
        first = self.code("A")
        last = self.code("one\n")
        self.close("002-new", *self.evidence(first, last), commit=False)
        self.assertPasses()
        self.commit("archive")
        self.assertPasses()

    def test_sibling_uncovered_revert_to_item_base(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        middle = self.code("B")
        last = self.code("one\n")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(first, middle), gate)
        self.assertColdWarm("002-a")
        self.git("mv", "work/3-done/2026-12/003-b.md", "work/2-active/003-b.md")
        self.commit("reopen B")
        self.assertColdWarm("002-a")

    def test_sibling_cannot_credit_path_absent_from_net_diff(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        self.code("temporary change")
        self.write("src/app.ts", "A")
        last = self.code("other", "src/other.ts")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(first, last), gate)
        self.assertColdWarm("002-a")

    def test_sibling_review_after_rename_does_not_cover_rename(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        self.git("mv", "src/app.ts", "src/renamed.ts")
        renamed = self.commit("rename app")
        last = self.code("B", "src/renamed.ts")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(renamed, last), gate)
        self.assertColdWarm("002-a")
        self.write("work/3-done/2026-12/003-b.md", item(self.approval(first, last), gate))
        self.commit("include rename in reviewed range")
        self.assertColdWarm()

    def test_sibling_cannot_credit_ambiguous_merge(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        self.git("switch", "-qc", "side")
        self.code("B")
        self.git("switch", "-q", "main")
        self.git("merge", "--no-ff", "-m", "merge side", "side")
        last = self.git("rev-parse", "HEAD")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(first, last), gate)
        self.assertColdWarm("002-a")

    def test_sibling_gap_with_unreadable_diff(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        gap = self.code("unreviewed")
        last = self.code("B")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(gap, last), gate, commit=False)
        run = subprocess.run

        def fail_gap_diff(args, **kwargs):
            if "diff" in args and first in args and gap in args:
                return subprocess.CompletedProcess(args, 1, "", "unreadable diff")
            return run(args, **kwargs)

        with mock.patch.object(subprocess, "run", fail_gap_diff):
            self.assertRejects("cannot read.*diff|002-a.*review is stale")

    def test_sibling_correction_during_check(self):
        self.open_item("002-a")
        self.open_item("003-b")
        first = self.code("A")
        last = self.code("B")
        review, gate = self.evidence(first, last)
        self.close("002-a", review, gate, commit=False)
        self.close("003-b", self.approval(first, last), gate, commit=False)
        run = subprocess.run
        corrected = False

        def correct_during_git(args, **kwargs):
            nonlocal corrected
            result = run(args, **kwargs)
            if not corrected and "status" in args:
                corrected = True
                self.write("work/3-done/2026-12/003-b.md", item(gate))
            return result

        with mock.patch.object(subprocess, "run", correct_during_git):
            self.assertRejects("changed during|002-a.*review is stale")

    def test_review_not_stale_after_another_items_code(self) -> None:
        self.open_item()
        mine = self.code("two\n")
        theirs = self.code("theirs\n", "src/other.ts")
        self.close("002-new", *self.evidence(mine, mine), commit=False)
        stderr = self.assertRejects(r"gate is stale: src/other\.ts")
        self.assertNotIn("review is stale", stderr)
        self.write("work/3-done/2026-12/002-new.md", item(*self.evidence(mine, theirs)))
        self.commit("close with current gate")
        self.assertPasses()

    def test_rebased_closeout(self) -> None:
        self.open_item()
        self.git("checkout", "-q", "-b", "worker")
        worker = self.code("two\n")
        self.git("checkout", "-q", "main")
        self.write("docs/notes.md", "main moved\n")
        self.commit("main prose")
        self.git("checkout", "-q", "worker")
        self.git("rebase", "-q", "main")
        rebased = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--ff-only", "worker")
        self.close("002-new", *self.evidence(rebased, rebased))
        self.assertPasses()
        self.assertNotEqual(worker, rebased)

    def test_evidence_on_a_branch_not_merged_is_rejected(self) -> None:
        self.open_item()
        self.git("checkout", "-q", "-b", "worker")
        worker = self.code("two\n")
        self.git("checkout", "-q", "main")
        self.write("src/app.ts", "two\n")
        self.commit("the same code, committed again on main")
        self.close("002-new", *self.evidence(worker, worker))
        self.assertRejects(r"002-new.*not reachable.*Review:", r"002-new.*not reachable.*Gate:")

    def test_archived_base_correction_uses_committed_notes_at_original_closeout(self) -> None:
        pre_slice = self.code("decision before Slice\n", "docs/tested.md")
        self.open_item()
        self.close("002-new", f"Base: {self.base}")
        closeout = self.git("rev-parse", "HEAD")
        self.assertRejects(r"002-new.*docs/tested\.md.*no Review:", r"002-new.*no Gate:")

        self.write("work/3-done/2026-12/002-new.md", item(f"Base: {pre_slice}"))
        self.assertRejects(r"002-new.*docs/tested\.md.*no Review:")
        self.commit("correct only the archived record")
        self.assertEqual(self.git("diff", "--name-only", closeout, "HEAD"), "work/3-done/2026-12/002-new.md")
        self.assertPasses()

    def test_late_base_after_archive_month_move_is_not_a_reclose(self) -> None:
        pre_slice = self.code("decision before Slice\n", "docs/tested.md")
        self.open_item()
        self.close("002-new")
        self.assertRejects(r"002-new.*no Review: range or Base:")

        old = "work/3-done/2026-12/002-new.md"
        new = "work/3-done/2027-01/002-new.md"
        (self.root / new).parent.mkdir()
        self.git("mv", old, new)
        self.write(new, item(f"Base: {pre_slice}"))
        self.commit("move archive month and add evidence in one commit")
        self.code("unrelated tested Markdown after closeout\n", "docs/tested.md")
        self.assertPasses()

    def test_archived_evidence_history_table(self) -> None:
        self.open_item()
        pre_closeout = self.code("reviewed policy\n", "docs/tested.md")
        self.write("src/app.ts", "code edited at closeout\n")
        self.close("002-new", f"Base: {self.base}")
        closeout = self.git("rev-parse", "HEAD")
        self.assertRejects(r"002-new.*docs/tested\.md.*no Review:", r"002-new.*no Gate:")
        path = "work/3-done/2026-12/002-new.md"
        later = self.code("unrelated code after closeout\n", "src/unrelated.ts")
        review, gate = self.evidence(closeout, closeout)
        # The source record can change without moving the proof endpoint.
        cases = (
            ("late valid proof names closeout", (review, gate), ()),
            ("review points after closeout", (self.evidence(later, closeout)[0], gate), (r"not reachable.*Review:",)),
            ("gate points after closeout", (review, self.evidence(closeout, later)[1]), (r"not reachable.*Gate:",)),
            ("gate before closeout misses code", (review, self.evidence(closeout, pre_closeout)[1]), (r"gate is stale: src/app\.ts",)),
            ("gate cites wrong tree", (review, gate.replace(f" {DAY}", f" (tree {later[:10]}) {DAY}")), (r"tree .* is not the tree",)),
            ("contradictory reviews", (review.replace("approved", "changes requested"), review, gate), (r"conflicting records.*Review:",)),
            ("contradictory gates", (review, gate.replace("pass", "fail"), gate), (r"conflicting records.*Gate:",)),
        )
        for case, notes, errors in cases:
            with self.subTest(case=case):
                self.write(path, item(*notes))
                self.commit(case)
                if errors:
                    self.assertRejects(*errors)
                else:
                    self.assertPasses()

    def test_cached_archived_verdict_changes_when_committed_evidence_is_removed_or_malformed(self) -> None:
        self.open_item()
        final = self.code("tested policy\n", "docs/tested.md")
        valid = self.evidence(final, final)
        self.close("002-new", *valid)
        path = "work/3-done/2026-12/002-new.md"
        for correction, error in (((), r"no Review: range or Base:"), (("Base: unknown",), r"malformed Base:")):
            with self.subTest(correction=correction):
                self.assertPasses()  # Warm the committed verdict before editing the record.
                self.write(path, item(*correction))
                self.commit("replace the archived evidence with unusable Notes")
                self.assertRejects(error)
                self.write(path, item(*valid))
                self.commit("restore the valid evidence")
        self.code("new unrelated code after closeout\n", "src/unrelated.ts")
        self.assertPasses()

    def test_archived_self_base_cannot_hide_code_in_closeout(self) -> None:
        self.open_item()
        self.write("docs/tested.md", "tested edit made in closeout\n")
        self.close("002-new", f"Base: {self.base}")
        closeout = self.git("rev-parse", "HEAD")
        self.assertRejects(r"002-new.*docs/tested\.md.*no Review:")
        for record in (f"Base: {closeout}", f"Review: approved by reviewer at {closeout}..{closeout} {DAY}"):
            with self.subTest(record=record):
                self.write("work/3-done/2026-12/002-new.md", item(record))
                self.commit("try using the closeout as its own baseline")
                self.assertRejects(r"002-new.*base .*must precede the closeout")

    def test_pending_docs_only_base_can_name_head(self) -> None:
        self.open_item()
        self.close("002-new", f"Base: {self.git('rev-parse', 'HEAD')}", commit=False)
        self.assertPasses()

    def test_docs_only_closeout(self) -> None:
        self.open_item()
        self.write("docs/notes.md", "new words\n")
        self.commit("words")
        self.close("002-new", f"Base: {self.base[:10]}")
        self.assertPasses()

    def test_docs_only_closeout_with_changes_requested(self) -> None:
        self.open_item()
        self.write("docs/notes.md", "new words\n")
        end = self.commit("words")
        self.close("002-new", f"Review: changes requested by reviewer at {self.base[:10]}..{end[:10]} {DAY}")
        self.assertPasses()

    # Rejected closeouts

    def test_missing_evidence(self) -> None:
        self.open_item()
        self.code("two\n")
        self.close("002-new")
        self.assertRejects(r"002-new.*no Review:")

    def test_code_closeout_without_review_or_gate(self) -> None:
        self.open_item()
        self.code("two\n")
        self.close("002-new", f"Base: {self.base[:10]}")
        self.assertRejects(r"002-new.*src/app\.ts.*no Review:", r"002-new.*no Gate:")

    def test_code_closeout_without_evidence_for_four_digit_item(self) -> None:
        self.open_item("1000-new")
        self.code("two\n")
        self.close("1000-new", f"Base: {self.base[:10]}")
        self.assertRejects(r"1000-new.*src/app\.ts.*no Review:", r"1000-new.*no Gate:")

    def test_stale_gate_after_code_fix(self) -> None:
        self.open_item()
        gated = self.code("two\n")
        fixed = self.code("three\n")
        review, gate = self.evidence(fixed, gated)
        self.close("002-new", review, gate)
        self.assertRejects(r"002-new.*stale.*src/app\.ts.*Gate: pass make verify at")

    def test_stale_review_after_code_fix(self) -> None:
        self.open_item()
        reviewed = self.code("two\n")
        fixed = self.code("three\n")
        review, gate = self.evidence(reviewed, fixed)
        self.close("002-new", review, gate)
        self.assertRejects(r"002-new.*stale.*src/app\.ts.*Review: approved")

    def test_failed_gate(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, _ = self.evidence(final, final)
        self.close("002-new", review, f"Gate: fail make verify at {final[:10]} {DAY}")
        self.assertRejects(r"002-new.*not a passing full gate.*Gate: fail")

    def test_gate_requires_configured_command_in_step_notes(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, gate = self.evidence(final, final)
        self.close("002-new", review, commit=False)
        for case, text, error in (
            ("absent", item(review), "no Gate: line"),
            ("header", item(review).replace("Why:", f"{gate}\nWhy:"), "no Gate: line"),
            ("wrong", item(review, gate.replace("make verify", "check:quick")), "not a passing full gate.*check:quick"),
            ("malformed", item(review, "Gate: pass"), "malformed Gate:"),
            ("correct", item(review, gate), None),
        ):
            with self.subTest(case=case):
                self.write("work/3-done/2026-12/002-new.md", text)
                self.stage()
                if error:
                    self.assertRejects(error, r"indented.*step's Notes", r"Gate: pass make verify at <commit>")
                else:
                    self.assertPasses()

    def test_changes_requested_is_not_approval(self) -> None:
        self.open_item()
        final = self.code("two\n")
        _, gate = self.evidence(final, final)
        self.close("002-new", f"Review: changes requested by reviewer at {self.base[:10]}..{final[:10]} {DAY}", gate)
        self.assertRejects(r"002-new.*not an approval")

    def test_conflicting_gate_records(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, gate = self.evidence(final, final)
        self.close("002-new", review, f"Gate: fail make verify at {final[:10]} 2026-12-01", gate)
        self.assertRejects(r"002-new.*conflict.*Gate: fail")

    def test_unresolved_revision(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, _ = self.evidence(final, final)
        self.close("002-new", review, f"Gate: pass make verify at 0123456789 {DAY}")
        self.assertRejects(r"002-new.*does not resolve.*0123456789")

    def test_review_without_range(self) -> None:
        self.open_item()
        final = self.code("two\n")
        _, gate = self.evidence(final, final)
        self.close("002-new", f"Review: approved by reviewer {DAY}", gate)
        self.assertRejects(r"002-new.*no <base>\.\.<commit> range")

    def test_records_written_as_list_bullets_count(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *(f"- {record}" for record in self.evidence(final, final)))
        self.assertPasses()

    def test_malformed_review_is_named_not_reported_missing(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, gate = self.evidence(final, final)
        self.close("002-new", f"{review} (approve with notes)", gate)
        stderr = self.assertRejects(r"002-new.*malformed Review: line `approved by .*\(approve with notes\)`")
        self.assertNotIn("has no Review: range or Base: record", stderr)
        self.assertNotIn("has no Review: line", stderr)

    def test_tested_markdown_edit_ends_docs_only(self) -> None:
        for tested in ("docs/tested.md", "docs/guide/new-page.md"):
            with self.subTest(tested=tested):
                self.git("reset", "--hard", self.base)
                self.open_item()
                self.write(tested, "changed\n")
                self.commit("tested doc")
                self.close("002-new", f"Base: {self.base[:10]}")
                self.assertRejects(rf"002-new.*{re.escape(tested)}.*no Review:")

    def test_markdown_below_a_tested_folder_is_docs(self) -> None:
        self.open_item()
        self.write("docs/guide/images/notes.md", "changed\n")
        self.commit("doc below the tested folder")
        self.close("002-new", f"Base: {self.base[:10]}")
        self.assertPasses()

    def test_docs_only_without_base(self) -> None:
        self.open_item()
        self.close("002-new")
        self.assertRejects(r"002-new.*no Review:.*or Base:")

    # One run names every missing record (item 312)

    def test_one_run_names_every_record_without_a_base(self) -> None:
        self.open_item()
        self.code("two\n")
        self.close("002-new")
        self.assertRejects(r"002-new.*has no Review: range or Base: record.*" + APPROVED_REVIEW + NOTES + r".*" + APPROVAL,
                           r"002-new.*has no Gate: line, required when the item changes code paths.*" + NOTES)

    def test_one_run_names_every_record_when_review_has_no_range(self) -> None:
        self.open_item()
        self.code("two\n")
        self.close("002-new", f"Review: approved by reviewer {DAY}")
        self.assertRejects(r"002-new.*has no <base>\.\.<commit> range.*" + APPROVED_REVIEW + NOTES + r".*" + APPROVAL,
                           r"002-new.*has no Gate: line, required when the item changes code paths.*" + NOTES)

    def test_one_run_names_a_missing_gate_beside_a_malformed_review(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, _ = self.evidence(final, final)
        self.close("002-new", f"{review} (approve with notes)")
        stderr = self.assertRejects(r"002-new.*malformed Review: line",
                                    r"002-new.*has no Gate: line, required when the item changes code paths.*" + NOTES)
        self.assertNotIn("has no Review: range or Base: record", stderr)
        self.assertNotIn("has no Review: line", stderr)

    def test_docs_only_item_with_a_malformed_gate_gets_only_a_conditional_review_demand(self) -> None:
        self.open_item()
        self.write("docs/notes.md", "new words\n")
        self.commit("words")
        self.close("002-new", f"Base: {self.base[:10]}", "Gate: pass")
        stderr = self.assertRejects(r"002-new.*malformed Gate: line `pass`",
                                    r"002-new.*has no Review: line, required when the item changes code paths.*"
                                    + APPROVED_REVIEW + NOTES + r".*" + APPROVAL)
        demands = [line for line in stderr.splitlines() if "no Review:" in line]
        self.assertTrue(all("required when the item changes code paths" in line for line in demands), stderr)

    def test_header_base_is_sent_to_a_steps_notes(self) -> None:
        # Header abridged from work/3-done/2026-12/306-continue-work-sequence.md, with no dependency and a header Base: line.
        header = "\n".join((
            "# Continue a project Sequence up to the next session break", "",
            "Why: An agent needs to know which work was assigned, when to pick up edits and where to stop without "
            "treating a written intention as permission to act.",
            "Done when: An explicit continuation follows the project Sequence to the next break and leaves a handoff, "
            "or stops earlier for a blocker or required decision.",
            "Stage: next", "Blocked by: nothing", "Kind: concept", "Rounds: 4 blocking reviews, 1 replan",
            "Source: Owner Sequence interview and confirmed draft scope, 2026-12-20.",
            "Planned: bc-draft-to-ready 2026-12-20",
            "Planned by: pi · openai-codex/gpt-6.3-astra:low",
            "Weight: Bounded execution across sessions → an explicit continuation skill and guarded checkpoint writes, "
            "not a scheduler.",
            f"Base: {self.base}", ""))
        self.open_item()
        self.code("two\n")
        self.write("work/2-active/002-new.md", header + "\n## Steps" + item().split("\n## Steps", 1)[1])
        self.stage()
        self.git("mv", "work/2-active/002-new.md", "work/3-done/2026-12/002-new.md")
        self.commit("close 002-new with a header Base:")
        self.assertRejects(r"002-new.*has no Review: range or Base: record.*`Base: <commit>`" + NOTES)

    def test_every_record_combination_names_what_it_lacks_in_one_run(self) -> None:
        # Exhaustive over Review x Gate x Base for an item that changes code paths. Invariant: one --check run
        # names each of {ranged Review:, approval, passing Gate:} the case lacks and none the case has.
        reviews = ("absent", "approved", "changes requested", "approved without range")
        for review_kind in reviews:
            for gate_kind in ("absent", "passing"):
                for base_kind in ("absent", "in Notes"):
                    with self.subTest(review=review_kind, gate=gate_kind, base=base_kind):
                        self.git("reset", "-q", "--hard", self.base)
                        self.open_item()
                        final = self.code("two\n")
                        review, gate = self.evidence(final, final)
                        notes = {"absent": [], "approved": [review],
                                 "changes requested": [review.replace("approved", "changes requested")],
                                 "approved without range": [f"Review: approved by reviewer {DAY}"]}[review_kind]
                        notes += [gate] if gate_kind == "passing" else []
                        notes += [f"Base: {self.base[:10]}"] if base_kind == "in Notes" else []
                        self.close("002-new", *notes)
                        if review_kind == "approved" and gate_kind == "passing":
                            self.assertPasses()
                            continue
                        stderr = self.assertRejects(r"002-new")
                        named = {
                            "ranged Review": re.search(APPROVED_REVIEW + NOTES, stderr) is not None,
                            "approval": re.search(APPROVAL + "|latest Review: line is not an approval", stderr) is not None,
                            "passing Gate": "has no Gate: line" in stderr,
                        }
                        lacks = {"ranged Review": review_kind in ("absent", "approved without range"),
                                 "approval": review_kind != "approved",
                                 "passing Gate": gate_kind == "absent"}
                        self.assertEqual(named, lacks, stderr)

    # The archive boundary

    def test_old_format_archive_raises_nothing(self) -> None:
        self.code("later\n")
        self.assertPasses()

    def test_archived_closeout_survives_later_unrelated_code(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final))
        self.code("three\n")
        self.write("work/3-done/2026-12/002-new.md", item(*self.evidence(final, final), "Later note."))
        self.commit("note")
        self.assertPasses()

    def test_month_folder_move_is_not_a_closeout(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final), archive="3-done")
        self.code("three\n")
        self.git("mv", "work/3-done/002-new.md", "work/3-done/2026-12/002-new.md")
        self.commit("archive by month")
        self.assertPasses()

    def test_reopened_old_item_needs_new_evidence(self) -> None:
        (self.work / "2-active").mkdir()
        self.git("mv", "work/3-done/2026-12/001-old.md", "work/2-active/001-old.md")
        self.commit("reopen")
        self.code("two\n")
        self.git("mv", "work/2-active/001-old.md", "work/3-done/2026-12/001-old.md")
        self.commit("close again")
        self.assertRejects(r"001-old.*no <base>\.\.<commit> range")

    def test_boundary_found_after_rebased_landing(self) -> None:
        self.git("reset", "-q", "--hard", self.first)
        self.git("checkout", "-q", "-b", "rollout")
        self.write(CONFIG, SETTINGS)
        self.commit("ship the closeout check")
        self.git("checkout", "-q", "main")
        self.write("work/3-done/2026-12/003-closed-meanwhile.md", item())
        self.commit("closed on main before the check landed")
        self.git("checkout", "-q", "rollout")
        self.git("rebase", "-q", "main")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--ff-only", "rollout")
        self.assertPasses()
        self.open_item()
        self.code("two\n")
        self.close("002-new")
        stderr = self.assertRejects(r"002-new")
        self.assertNotIn("003-closed-meanwhile", stderr)

    def test_boundary_found_after_merge_landing(self) -> None:
        """The check lands by a merge commit while main closed an item (old-format records) in parallel."""
        self.git("reset", "-q", "--hard", self.first)
        self.git("checkout", "-q", "-b", "rollout")
        self.write(CONFIG, SETTINGS)
        self.commit("ship the closeout check")
        self.git("checkout", "-q", "main")
        self.write("work/3-done/2026-12/003-closed-meanwhile.md", item("Review: approved by someone 2026-12-01"))
        self.commit("closed on main while the check was on its branch")
        self.git("merge", "-q", "--no-ff", "-m", "merge rollout", "rollout")
        self.assertPasses()
        self.open_item()
        self.code("two\n")
        self.close("002-new")
        stderr = self.assertRejects(r"002-new")
        self.assertNotIn("003-closed-meanwhile", stderr)

    def merge_closing(self, name: str, evidence: bool) -> None:
        """Merge a branch that changed code and move `name` into 3-done/ inside the merge commit."""
        start = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "-b", "feature")
        final = self.code("two\n")
        self.git("checkout", "-q", "main")
        self.write("docs/notes.md", "main moved on\n")
        self.commit("docs on main")
        self.git("merge", "-q", "--no-ff", "--no-commit", "feature")
        notes = (f"Review: approved by reviewer at {start[:10]}..{final[:10]} {DAY}",
                 f"Gate: pass make verify at {final[:10]} {DAY}") if evidence else ()
        self.close(name, *notes, commit=False)
        self.git("commit", "-q", "-m", "merge feature and close it")

    def test_closeout_inside_merge_commit_is_checked(self) -> None:
        self.open_item()
        self.merge_closing("002-new", evidence=False)
        self.assertRejects(r"002-new\.md \(closeout [0-9a-f]{12}\) has no Review: range")

    def test_closeout_inside_merge_commit_with_evidence(self) -> None:
        self.open_item()
        self.merge_closing("002-new", evidence=True)
        self.assertPasses()

    def test_dropped_item_is_not_checked(self) -> None:
        self.open_item()
        self.code("two\n")
        (self.work / "4-dropped/2026-12").mkdir(parents=True)
        self.git("mv", "work/2-active/002-new.md", "work/4-dropped/2026-12/002-new.md")
        self.commit("drop 002-new")
        self.assertPasses()

    def test_base_that_does_not_resolve(self) -> None:
        self.open_item()
        self.close("002-new", "Base: 0123456789")
        self.assertRejects(r"002-new.*base 0123456789 .*does not resolve")

    def test_base_not_reachable_from_closeout(self) -> None:
        self.git("checkout", "-q", "-b", "elsewhere")
        other = self.code("elsewhere\n")
        self.git("checkout", "-q", "main")
        self.open_item()
        self.close("002-new", f"Base: {other[:10]}")
        self.assertRejects(r"002-new.*not reachable from the closeout")

    def test_changes_requested_conflicting_with_approval(self) -> None:
        self.open_item()
        final = self.code("two\n")
        review, gate = self.evidence(final, final)
        self.close("002-new", f"Review: changes requested by other at {self.base[:10]}..{final[:10]} 2026-12-07", review, gate)
        self.assertRejects(r"002-new.*conflicting records")

    def test_closeout_commit_that_changes_code(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.write("src/app.ts", "three\n")
        self.close("002-new", *self.evidence(final, final))
        self.assertRejects(r"002-new.*gate is stale: src/app.ts")

    def test_shallow_clone_skips(self) -> None:
        self.open_item()
        self.code("two\n")
        self.close("002-new")
        shallow = self.root.parent / "shallow"
        self.git("clone", "-q", "--depth", "2", f"file://{self.root}", str(shallow))
        self.assertSkips(shallow / "work")

    # Cached verdicts

    def cache_file(self) -> Path:
        return self.root / self.git("rev-parse", "--git-path", "work-index-closeout-cache")

    def test_passed_committed_closeout_is_cached(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final))
        self.assertPasses()
        self.assertIn("work/3-done/2026-12/002-new.md", self.cache_file().read_text())
        self.assertPasses()

    def test_cache_from_another_script_version_is_ignored(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final))
        self.assertPasses()
        cache = self.cache_file()
        original = cache.read_text()
        version, rest = original.split(" ", 1)
        cache.write_text(f"{'0' * len(version)} {rest}")
        self.assertPasses()
        self.assertEqual(cache.read_text(), original)

    def test_unreadable_cache_is_rechecked_not_a_crash(self) -> None:
        self.open_item()
        final = self.code("two\n")
        self.close("002-new", *self.evidence(final, final))
        self.cache_file().parent.mkdir(parents=True, exist_ok=True)
        self.cache_file().write_bytes(b"\xff\xfe not utf-8")
        self.assertPasses()
        self.assertIn("work/3-done/2026-12/002-new.md", self.cache_file().read_text())

    def test_failed_and_pending_closeouts_are_not_cached(self) -> None:
        self.open_item("002-new")
        self.open_item("003-new")
        final = self.code("two\n")
        self.close("002-new")
        self.close("003-new", *self.evidence(final, final), commit=False)
        self.assertRejects(r"002-new")
        cached = self.cache_file().read_text() if self.cache_file().exists() else ""
        self.assertNotIn("002-new", cached)
        self.assertNotIn("003-new", cached)

    # History unavailable

    def assertSkips(self, work: Path) -> None:
        with redirect_stderr(StringIO()) as stderr:
            code = run_index(["--check", str(work)])
        lines = stderr.getvalue().splitlines()
        self.assertEqual(code, 0, lines)
        self.assertEqual(len(lines), 1, lines)
        self.assertRegex(lines[0], r"closeout evidence check skipped")

    def test_one_commit_snapshot_skips(self) -> None:
        self.open_item()
        self.code("two\n")
        self.close("002-new")
        snapshot = self.root.parent / "snapshot"
        shutil.copytree(self.root, snapshot, ignore=shutil.ignore_patterns(".git"))
        for args in (("init", "-q"), ("add", "-A"), ("-c", "user.email=t@example.invalid", "-c", "user.name=t",
                                                       "-c", "commit.gpgsign=false", "commit", "-q", "-m", "snapshot")):
            self.git(*args, cwd=snapshot)
        self.assertSkips(snapshot / "work")

    def test_not_a_git_repository_skips(self) -> None:
        plain = self.root.parent / "plain"
        shutil.copytree(self.root, plain, ignore=shutil.ignore_patterns(".git"))
        self.assertSkips(plain / "work")

    def test_pre_commit_copy_skips_despite_hook_environment(self) -> None:
        """The pre-commit hook checks a staged copy of work/ outside the repository while git sets GIT_DIR."""
        self.open_item()
        self.code("two\n")
        self.close("002-new", commit=False)
        staged = self.root.parent / "staged"
        shutil.copytree(self.work, staged / "work")
        (staged / CONFIG).parent.mkdir()
        (staged / CONFIG).write_text(SETTINGS)
        with mock.patch.dict(os.environ, {"GIT_DIR": str(self.root / ".git"), "GIT_INDEX_FILE": str(self.root / ".git/index")}):
            self.assertSkips(staged / "work")


@pytest.fixture
def question_check(tmp_path, monkeypatch, capsys):
    work = tmp_path / "work"
    for folder, name in (("3-done/2026-12", "107-save-view"), ("4-dropped/2026-12", "218-drop-view"),
                         ("3-done/2026-12", "1000-find-view"),
                         ("2-active", "122-active-view"), ("1-drafts", "199-plan-view"),
                         ("1-ready", "200-ready-view")):
        path = work / folder / f"{name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        plan = item()
        if folder == "1-ready":
            plan = plan.replace("Blocked by: nothing", "Blocked by: nothing\nPlanned: fixture\nDependencies: none new")
        path.write_text(plan)
    (work / "README.md").write_text(f"{INDEX['START']}\n{INDEX['END']}\n")
    (work / "0-ideas.md").write_text("# Ideas\n")
    config = tmp_path / CONFIG
    config.parent.mkdir()
    config.write_text('question_project = "sample"\nquestion_command = ["fixture-questions", "sample"]\n')
    commands = tmp_path / "bin"
    commands.mkdir()
    monkeypatch.setenv("PATH", str(commands), prepend=os.pathsep)

    def check(response=None, exit_code=0):
        if response is not None or exit_code:
            command = commands / "fixture-questions"
            command.write_text(f"#!{sys.executable}\nimport sys\nassert sys.argv[1:] == ['sample']\n"
                               f"print({json.dumps(response)!r})\nraise SystemExit({exit_code})\n")
            command.chmod(0o755)
        assert run_index([str(work)]) == 0
        assert capsys.readouterr().err == ""
        assert run_index(["--check", str(work)]) == 0
        return capsys.readouterr().err.splitlines()

    return check


def question(title, filename="question.md", status="open", project="sample"):
    return {"title": title, "path": f"questions/{filename}", "status": status, "project": project}


def test_questions_name_closed_items_by_slug_number_or_filename(question_check):
    rows = []
    for name in ("107-save-view", "218-drop-view", "1000-find-view"):
        number = name.split("-", 1)[0]
        rows += [(row, name) for row in (
            question(f"Decision on `{name}`"), question(f"{number}: A decision"),
            question(f"About {number} and the view"),
            question("Decision in the filename", f"2026-12-08-{name}-decision.md"),
        )]
    lines = question_check([row for row, _ in rows])
    assert len(lines) == len(rows)
    for line, (row, name) in zip(lines, rows):
        assert line.startswith("work-index: warning:")
        assert row["title"] in line and row["path"] in line and name in line


def test_questions_ignore_non_open_non_project_and_non_closed_references(question_check):
    matching = question("107: Matching question")
    lines = question_check([
        matching, question("107: Answered question", status="answered"),
        question("107: Withdrawn question", status="withdrawn"), question("107: Other project", project="other"),
        question("122-active-view: Active item"), question("199: Draft item"), question("200-ready-view"),
        question("1107: Longer number"), question("a107: Not an item number"), question("1070 Other number"),
        question("107-save-viewer: Different slug"), question("107. Wrong separator"),
        {**question("Item name in the directory only"), "path": "107-save-view/question.md"},
    ])
    assert len(lines) == 1 and matching["title"] in lines[0]


def test_missing_question_command_is_silent(question_check):
    assert question_check() == []


def test_failed_question_command_warns_without_failing_the_check(question_check):
    assert question_check(exit_code=2) == ["work-index: warning: could not read open questions from question_command"]
