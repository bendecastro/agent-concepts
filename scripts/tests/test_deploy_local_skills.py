"""The contributor installer never replaces a skill it did not create, and --uninstall removes only its own links.

Each test loads the script with HOME and XDG_CONFIG_HOME pointed at pytest's tmp_path, so the real
home folder is never read or written. The script still deploys this repository's real concepts, as
relative links inside that temporary home.
"""

import importlib.util
import os
from pathlib import Path
import sys

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "deploy-local-skills.py"
REPO = SCRIPT.parents[1]
NAME = "bc-performance-guardrails"  # a deployed public concept


@pytest.fixture
def deploy(tmp_path, monkeypatch):
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    spec = importlib.util.spec_from_file_location("deploy_local_skills_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.HOME == home, "the script must read the temporary home, never the real one"
    return module


@pytest.fixture
def run(deploy, monkeypatch, capsys):
    def invoke(*args):
        monkeypatch.setattr(sys, "argv", ["deploy-local-skills.py", *args])
        assert deploy.main() == 0
        return capsys.readouterr().out
    return invoke


def report_lines(out, verb):
    return [line for line in out.splitlines() if line.startswith(verb)]


def foreign_skill(tmp_path, name=NAME):
    """A skill folder that belongs to someone else, outside this repository."""
    folder = tmp_path / "their-collection" / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text("---\nname: theirs\n---\n")
    return folder


def test_skip_skill_omits_all_its_aliases_but_skip_alias_only_omits_that_name(deploy, run):
    run("--skip", "bc-tdd", "--skip", "guardrails", "--skip", "bc-design", "--skip", "ui-design")

    for folder in (deploy.GLOBAL_SKILLS, deploy.PI_SKILLS, deploy.CLAUDE_SKILLS):
        names = {link.name for link in folder.iterdir()}
        assert not names & {"bc-tdd", "tdd", "guardrails", "bc-design", "ui-design", "bc-ui-design"}
        assert {"bc-performance-guardrails", "bc-guardrails"} <= names


def test_foreign_symlink_with_a_concept_name_is_kept(deploy, run, tmp_path):
    foreign = foreign_skill(tmp_path)
    link = deploy.GLOBAL_SKILLS / NAME
    link.parent.mkdir(parents=True)
    link.symlink_to(foreign)

    out = run()

    assert link.resolve() == foreign.resolve()
    assert any(NAME in line for line in report_lines(out, "skip")), out


def test_own_stale_link_into_this_repo_is_replaced(deploy, run):
    link = deploy.GLOBAL_SKILLS / NAME
    link.parent.mkdir(parents=True)
    retired = REPO / "concepts" / "retired-concept" / "body"  # no longer in the repository
    link.symlink_to(deploy.rel_target(retired, link.parent))

    out = run()

    assert link.resolve() == (REPO / "concepts" / NAME / "body").resolve()
    assert report_lines(out, "update"), out


def alias_of_repo(tmp_path):
    """Another path to this same checkout, like an old synced path that symlinks to it."""
    alias = tmp_path / "old-synced-path"
    alias.symlink_to(REPO)
    return alias


def other_checkout(tmp_path):
    """A different checkout with a concept of the same name."""
    body = tmp_path / "other-checkout" / "concepts" / NAME / "body"
    body.mkdir(parents=True)
    (body / "SKILL.md").write_text("---\nname: other\n---\n")
    return body


def test_link_through_a_symlinked_path_to_this_checkout_is_own_and_repointed(deploy, run, tmp_path):
    link = deploy.GLOBAL_SKILLS / NAME
    link.parent.mkdir(parents=True)
    link.symlink_to(alias_of_repo(tmp_path) / "concepts" / NAME / "body")

    out = run()

    assert os.readlink(link) == deploy.rel_target(REPO / "concepts" / NAME / "body", link.parent)
    assert report_lines(out, "update"), out


def test_link_into_a_different_checkout_stays_skipped(deploy, run, tmp_path):
    other = other_checkout(tmp_path)
    link = deploy.GLOBAL_SKILLS / NAME
    link.parent.mkdir(parents=True)
    link.symlink_to(other)

    out = run()

    assert os.readlink(link) == str(other)
    assert any(str(link) in line for line in report_lines(out, "skip")), out


def test_uninstall_removes_alias_link_and_keeps_other_checkout_link(deploy, run, tmp_path):
    deploy.GLOBAL_SKILLS.mkdir(parents=True)
    alias_link = deploy.GLOBAL_SKILLS / NAME
    alias_link.symlink_to(alias_of_repo(tmp_path) / "concepts" / NAME / "body")
    other_link = deploy.GLOBAL_SKILLS / "other-checkout-skill"
    other_link.symlink_to(other_checkout(tmp_path))

    run("--uninstall")

    assert not os.path.lexists(alias_link)
    assert other_link.is_symlink()


def test_dry_run_reports_alias_repoint_without_writing(deploy, run, tmp_path):
    link = deploy.GLOBAL_SKILLS / NAME
    link.parent.mkdir(parents=True)
    before = str(alias_of_repo(tmp_path) / "concepts" / NAME / "body")
    link.symlink_to(before)

    out = run("--dry-run")

    assert os.readlink(link) == before
    assert any(str(link) in line for line in report_lines(out, "update")), out


def test_alias_link_to_a_concept_missing_here_is_left_alone(deploy, run, tmp_path):
    link = deploy.GLOBAL_SKILLS / "zz-no-such-concept"
    link.parent.mkdir(parents=True)
    before = str(alias_of_repo(tmp_path) / "concepts" / "zz-no-such-concept" / "body")
    link.symlink_to(before)

    out = run()

    assert os.readlink(link) == before
    assert str(link) not in out


def test_private_concept_link_is_own_and_uninstalled(deploy, run):
    private_body = deploy.PRIVATE_CONCEPTS / "zz-private-check" / "body"
    private_body.mkdir(parents=True)
    (private_body / "SKILL.md").write_text("---\nname: zz-private-check\n---\n")
    run()
    link = deploy.GLOBAL_SKILLS / "zz-private-check"
    assert link.is_symlink()

    run("--uninstall")

    assert not os.path.lexists(link)


def test_uninstall_removes_only_own_links(deploy, run, tmp_path):
    run()
    foreign = foreign_skill(tmp_path)
    clash = deploy.GLOBAL_SKILLS / NAME
    clash.unlink()
    clash.symlink_to(foreign)
    other = foreign_skill(tmp_path, "their-other-skill")
    (deploy.GLOBAL_SKILLS / "their-other-skill").symlink_to(other)
    own_folder = deploy.GLOBAL_SKILLS / "their-folder"
    own_folder.mkdir()
    (own_folder / "SKILL.md").write_text("theirs\n")

    out = run("--uninstall")

    assert clash.resolve() == foreign.resolve()
    assert (deploy.GLOBAL_SKILLS / "their-other-skill").resolve() == other.resolve()
    assert (own_folder / "SKILL.md").read_text() == "theirs\n"
    remaining = {entry.name for entry in deploy.GLOBAL_SKILLS.iterdir() if entry.is_symlink()}
    assert remaining == {NAME, "their-other-skill"}
    for target in (deploy.PI_SKILLS, deploy.CLAUDE_SKILLS):
        assert not any(entry.is_symlink() for entry in target.iterdir()), target
    assert report_lines(out, "remove"), out


def test_uninstall_dry_run_changes_nothing(deploy, run):
    run()
    link = deploy.GLOBAL_SKILLS / NAME

    out = run("--uninstall", "--dry-run")

    assert link.is_symlink()
    assert report_lines(out, "remove"), out


def test_uninstall_rejects_deploy_only_flags(deploy, run, capsys):
    run()

    with pytest.raises(SystemExit) as refused:
        run("--uninstall", "--force")

    assert refused.value.code == 2
    assert "--uninstall" in capsys.readouterr().err


SHIPPED_ROLE = REPO / "concepts" / "bc-ready-to-done" / "body" / "agents" / "bc-drain-reviewer.md"


def installed_role(deploy, text):
    folder = deploy.HOME / ".pi" / "agent" / "agents"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / SHIPPED_ROLE.name
    path.write_text(text)
    return path


def snapshot(folder):
    return {p.name: p.read_bytes() for p in folder.iterdir()}


def test_identical_installed_role_is_silent(deploy, run):
    installed_role(deploy, SHIPPED_ROLE.read_text())
    assert not report_lines(run("--dry-run"), "WARN")


def test_installed_role_with_a_different_body_warns_with_first_differing_line(deploy, run):
    path = installed_role(deploy, SHIPPED_ROLE.read_text() + "\nOld extra wording.\n")
    before = snapshot(path.parent)
    out = run()
    warns = report_lines(out, "WARN")
    assert len(warns) == 1 and str(path) in warns[0] and "Old extra wording." in warns[0], out
    assert snapshot(path.parent) == before


def test_only_a_model_pin_differing_is_silent(deploy, run):
    text = SHIPPED_ROLE.read_text().replace("tools:", "model: some/pinned-model\ntools:", 1)
    installed_role(deploy, text)
    assert not report_lines(run("--dry-run"), "WARN")


def test_missing_tool_budget_warns(deploy, run):
    text = "\n".join(l for l in SHIPPED_ROLE.read_text().split("\n") if not l.startswith("toolBudget:"))
    path = installed_role(deploy, text)
    warns = report_lines(run("--dry-run"), "WARN")
    assert len(warns) == 1 and str(path) in warns[0] and "toolBudget" in warns[0], warns


def test_no_pi_agents_folder_is_silent_and_not_created(deploy, run):
    out = run("--dry-run")
    assert not report_lines(out, "WARN")
    assert not (deploy.HOME / ".pi" / "agent" / "agents").exists()


def test_uninstall_does_not_check_roles(deploy, run):
    installed_role(deploy, "---\nname: x\n---\nstale\n")
    assert not report_lines(run("--uninstall", "--dry-run"), "WARN")
