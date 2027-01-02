"""Walk the mechanical cells of the session-handoff state model in throwaway stores."""
from __future__ import annotations

import errno
import hashlib
import itertools
import json
import os
import runpy
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "body/handoff_store.py"
NOW = datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc)
DAY = timedelta(days=1)
IGNORE_LINE = ".bc-agent/handoffs/"


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True, text=True).stdout.strip()


def commit(folder, message="fixture"):
    git(folder, "add", "-A")
    git(folder, "-c", "user.name=Fixture", "-c", "user.email=test@example.org", "-c", "commit.gpgsign=false",
        # A commit starts maintenance in the background; its lock file would show up in files() comparisons.
        "-c", "maintenance.auto=false", "commit", "--allow-empty", "-qm", message)


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "project"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    commit(root)
    return root


@pytest.fixture
def store(repo):
    return repo / ".bc-agent/handoffs"


@pytest.fixture
def run(monkeypatch, capsys):
    """Run one command from a folder; return its exit code, stdout and stderr."""
    def call(folder, *args, now=NOW):
        monkeypatch.chdir(folder)
        code = runpy.run_path(str(SCRIPT))["main"]([str(a) for a in args], now=now)
        out, err = capsys.readouterr()
        return code, out, err
    return call


def handoff(folder, name="a.md", *, created="2026-12-23T09:00:00Z", item=None, run_folder=None, text="body"):
    folder.mkdir(parents=True, exist_ok=True)
    lines = ["---", 'focus: "search"']
    if created is not None:
        lines.append(f"created: {created}")
    if item:
        lines.append(f"work_item: {item}")
    if run_folder:
        lines.append(f"run_folder: {run_folder}")
    path = folder / name
    path.write_text("\n".join([*lines, "---", "", text, ""]), encoding="utf-8")
    return path


def files(folder):
    """Every file under a folder with its content; empty when the folder is absent."""
    return {str(p.relative_to(folder)): p.read_bytes()
            for p in sorted(folder.rglob("*")) if p.is_file()}


def exclude_lines(repo):
    return (repo / ".git/info/exclude").read_text().splitlines().count(IGNORE_LINE)


# Resolve


def test_resolve_in_a_linked_worktree_names_the_main_checkouts_store_and_creates_nothing(repo, store, run, tmp_path):
    git(repo, "worktree", "add", "-q", tmp_path / "linked", "-b", "side")
    before = files(repo)
    for folder in (repo, tmp_path / "linked"):
        code, out, _ = run(folder, "resolve")
        assert (code, out.splitlines()) == (0, [f"Store: {store}"])
    assert files(repo) == before
    assert not (repo / ".bc-agent").exists()
    assert not (tmp_path / "linked/.bc-agent").exists()


def test_a_repository_git_refuses_to_read_is_not_mistaken_for_a_folder_outside_git(repo, run, monkeypatch):
    monkeypatch.setenv("GIT_TEST_ASSUME_DIFFERENT_OWNER", "1")
    code, out, err = run(repo, "resolve")
    assert (code, out) == (1, "")
    assert "dubious ownership" in err


@pytest.mark.parametrize("command", ["resolve", "ensure-ignore", "list"])
def test_a_main_checkout_git_refuses_to_read_is_not_mistaken_for_no_work_tree(repo, run, tmp_path, monkeypatch, command):
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", linked, "-b", "side")
    handoff(repo / ".handoffs/active")
    config = tmp_path / "gitconfig"
    config.write_text(f"[safe]\n\tdirectory = {linked}\n")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
    monkeypatch.setenv("GIT_TEST_ASSUME_DIFFERENT_OWNER", "1")
    before = files(repo)
    code, out, err = run(linked, command)
    assert (code, out) == (1, "")
    assert "dubious ownership" in err and str(repo) in err
    assert files(repo) == before


@pytest.mark.parametrize("command", ["resolve", "ensure-ignore", "list"])
@pytest.mark.parametrize("place", ["project", "linked"])
def test_a_git_too_old_for_absolute_paths_stops(repo, run, tmp_path, monkeypatch, place, command):
    """Before 2.31, `git rev-parse` echoes the option it does not know and exits 0."""
    git(repo, "worktree", "add", "-q", tmp_path / "linked", "-b", "side")
    handoff(repo / ".handoffs/active")
    before = files(repo)
    (tmp_path / "bin").mkdir()
    old_git = tmp_path / "bin/git"
    old_git.write_text('#!/bin/sh\nfor arg; do shift; case $arg in --path-format=*) arg=--unknown-format=absolute ;; esac\n'
                       f'set -- "$@" "$arg"; done\nexec {shutil.which("git")} "$@"\n')
    old_git.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}")
    code, out, err = run(tmp_path / place, command)
    assert (code, out) == (1, "")
    assert err.startswith("stopped: ") and "git 2.31" in err
    assert files(repo) == before


def test_resolve_outside_git_keys_the_home_store_by_the_resolved_folder(tmp_path, run):
    folder = tmp_path / "real" / "manual"
    folder.mkdir(parents=True)
    (tmp_path / "alias").symlink_to(tmp_path / "real")
    digest = hashlib.sha256(str(folder.resolve()).encode()).hexdigest()
    code, out, _ = run(tmp_path / "alias/manual", "resolve")
    assert (code, out.splitlines()) == (0, [f"Store: {tmp_path / 'home/.agent-handoffs' / ('manual-' + digest)}"])
    assert not (tmp_path / "home/.agent-handoffs").exists()


# Migrate: `resolve` with a legacy store


def test_migration_ignores_the_new_path_before_the_first_move_and_keeps_every_file(repo, store, run, monkeypatch):
    legacy = repo / ".handoffs"
    waiting = handoff(legacy / "active", "a.md", text="waiting")
    old = handoff(legacy / "consumed", "b.md", text="old")
    (legacy / "active/.DS_Store").write_text("x")
    os.utime(old, (1000, 1000))
    before = files(legacy)
    ignored_at_move = []
    rename = os.rename

    def watched(src, dst, **kwargs):
        ignored_at_move.append(subprocess.run(["git", "-C", repo, "check-ignore", "-q", dst]).returncode)
        return rename(src, dst, **kwargs)

    monkeypatch.setattr(os, "rename", watched)
    code, out, _ = run(repo, "resolve")
    assert code == 0
    assert out.splitlines() == [f"Store: {store}", f"Migrated 3 file(s) from {legacy}"]
    assert ignored_at_move == [0, 0, 0]
    assert files(store) == before
    assert (store / "consumed/b.md").stat().st_mtime == 1000
    assert not waiting.exists() and not legacy.exists()
    assert exclude_lines(repo) == 1
    assert git(repo, "status", "--porcelain") == ""

    code, out, _ = run(repo, "resolve")
    assert (code, out.splitlines()) == (0, [f"Store: {store}"])


def test_a_name_collision_stays_in_the_legacy_store_and_is_reported_every_time(repo, store, run):
    kept = {name: handoff(repo / ".handoffs" / name, "same.md", text="legacy " + name) for name in ("active", "consumed")}
    for name in kept:
        handoff(store / name, "same.md", text="new " + name)
    handoff(repo / ".handoffs/active", "other.md")
    before = files(store)
    code, out, _ = run(repo, "resolve")
    left = f"left in place, name already in the new store: {kept['active']}, {kept['consumed']}"
    assert (code, out.splitlines()[1]) == (0, f"Migrated 1 file(s) from {repo / '.handoffs'}; {left}")
    assert files(store) == {**before, "active/other.md": files(store)["active/other.md"]}
    assert [b"legacy " + name.encode() in kept[name].read_bytes() for name in kept] == [True, True]
    assert run(repo, "resolve")[1].splitlines()[1] == f"Migrated 0 file(s) from {repo / '.handoffs'}; {left}"


def test_the_report_names_the_moved_files_git_tracked(repo, store, run):
    legacy = repo / ".handoffs"
    tracked = [handoff(legacy / "active", "a[1].md"), handoff(legacy / "consumed", "old.md")]
    left = handoff(legacy / "active", "same.md")
    commit(repo)
    handoff(legacy / "active", "a1.md")
    handoff(store / "active", "same.md")
    code, out, _ = run(repo, "resolve")
    assert (code, out.splitlines()[1:]) == (0, [
        f"Migrated 3 file(s) from {legacy}; tracked by git, which now shows them as deleted: {tracked[0]}, {tracked[1]}; "
        f"left in place, name already in the new store: {left}"])
    assert set(files(store)) == {"active/a[1].md", "active/a1.md", "active/same.md", "consumed/old.md"}


def test_a_migration_interrupted_between_files_finishes_on_the_next_run(repo, store, run, monkeypatch):
    for name in ("a.md", "b.md", "c.md"):
        handoff(repo / ".handoffs/active", name, text=name)
    expected = files(repo / ".handoffs")
    rename, moved = os.rename, []

    def killed_at_the_second(src, dst, **kwargs):
        if moved:
            raise KeyboardInterrupt
        moved.append(rename(src, dst, **kwargs))

    monkeypatch.setattr(os, "rename", killed_at_the_second)
    with pytest.raises(KeyboardInterrupt):
        run(repo, "resolve")
    monkeypatch.setattr(os, "rename", rename)
    assert {**files(store), **files(repo / ".handoffs")} == expected
    assert len(files(store)) == 1
    assert run(repo, "resolve")[0] == 0
    assert files(store) == expected
    assert not (repo / ".handoffs").exists()
    assert exclude_lines(repo) == 1


@pytest.fixture
def rival(tmp_path, monkeypatch):
    """Let another session act just before a command asks git about the ignore, as a real race would."""
    def install(command):
        folder = tmp_path / "bin"
        folder.mkdir()
        shim = folder / "git"
        shim.write_text(f'#!/bin/sh\ncase " $* " in *" check-ignore "*) {command} ;; esac\nexec {shutil.which("git")} "$@"\n')
        shim.chmod(0o755)
        monkeypatch.setenv("PATH", f"{folder}{os.pathsep}{os.environ['PATH']}")
    return install


def test_a_legacy_file_taken_by_an_old_pickup_mid_migration_is_reported_as_claimed(repo, store, run, rival):
    legacy = repo / ".handoffs"
    taken = handoff(legacy / "active", "a.md")
    handoff(legacy / "active", "b.md")
    (legacy / "consumed").mkdir()
    rival(f"mv '{taken}' '{legacy}/consumed/' 2>/dev/null")
    code, out, _ = run(repo, "resolve")
    assert (code, out.splitlines()[1]) == (0, f"Migrated 1 file(s) from {legacy}; claimed by another session: {taken}")
    assert list(files(store)) == ["active/b.md"]
    assert list(files(legacy)) == ["consumed/a.md"]


def test_a_legacy_file_another_migration_moved_first_is_claimed_not_a_collision(repo, store, run, rival):
    taken = handoff(repo / ".handoffs/active")
    rival(f"mkdir -p '{store}/active'; mv '{taken}' '{store}/active/' 2>/dev/null")
    code, out, _ = run(repo, "resolve")
    assert (code, out.splitlines()[1]) == (
        0, f"Migrated 0 file(s) from {repo / '.handoffs'}; claimed by another session: {taken}")
    assert list(files(store)) == ["active/a.md"]


@pytest.mark.parametrize("taken", [True, False])
def test_a_failed_rename_means_claimed_only_when_the_file_is_gone(repo, store, run, monkeypatch, taken):
    source = handoff(repo / ".handoffs/active")
    rename = os.rename

    def refused(src, dst, **kwargs):  # macOS reports EINVAL when a rival takes the last file and its folder
        if taken:
            rename(src, dst, **kwargs)
        raise OSError(errno.EINVAL, "Invalid argument")

    monkeypatch.setattr(os, "rename", refused)
    code, out, err = run(repo, "resolve")
    if taken:
        assert code == 0, err
        assert (code, out.splitlines()[1]) == (
            0, f"Migrated 0 file(s) from {repo / '.handoffs'}; claimed by another session: {source}")
    else:
        assert (code, source.exists()) == (1, True)
        assert "Invalid argument" in err


@pytest.mark.skipif(os.geteuid() == 0, reason="root searches every folder")
def test_a_rename_refused_in_an_unsearchable_folder_is_not_claimed(repo, run):
    source = handoff(repo / ".handoffs/active")
    source.parent.chmod(0o600)
    try:
        code, _, err = run(repo, "resolve")
    finally:
        source.parent.chmod(0o700)
    assert (code, source.exists()) == (1, True)
    assert "Permission denied" in err


def parallel(folder, count, *args):
    children = [subprocess.Popen([sys.executable, SCRIPT, *map(str, args)], cwd=folder, text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(count)]
    return [(*child.communicate(timeout=60), child.returncode) for child in children]


def test_sessions_migrating_at_once_move_each_file_exactly_once(repo, store):
    for index in range(60):
        handoff(repo / ".handoffs" / ("active" if index % 2 else "consumed"), f"{index}.md", text=str(index))
    expected = files(repo / ".handoffs")
    results = parallel(repo, 6, "resolve")
    assert [(code, err) for _, err, code in results] == [(0, "")] * 6
    assert files(store) == expected
    assert not (repo / ".handoffs").exists()
    moved = [int(out.split("Migrated ")[1].split()[0]) for out, _, _ in results if "Migrated" in out]
    assert sum(moved) == 60


# Ignore


def test_ensure_ignore_adds_one_exclude_line_only_when_nothing_else_ignores_the_store(repo, run):
    exclude = repo / ".git/info/exclude"
    exclude.write_text("*.log")
    for _ in range(2):
        assert run(repo, "ensure-ignore")[0] == 0
    assert exclude.read_text() == f"*.log\n{IGNORE_LINE}\n"

    exclude.write_text("")
    (repo / ".bc-agent").mkdir()
    (repo / ".bc-agent/.gitignore").write_text("handoffs/\n")
    assert run(repo, "ensure-ignore")[0] == 0
    assert exclude.read_text() == ""


def test_a_negation_the_exclude_cannot_override_stops_before_anything_moves(repo, store, run):
    (repo / ".gitignore").write_text("!.bc-agent/\n!.bc-agent/**\n")
    active = repo / ".handoffs/active"
    for name in ("a.md", "b.md"):
        handoff(active, name)
    handoff(repo / ".handoffs/consumed", "old.md")
    before = files(repo / ".handoffs")
    for command in ("resolve", "ensure-ignore"):
        code, _, err = run(repo, command)
        assert code == 1
        assert err.startswith(f"stopped: git still does not ignore {store}")
        waiting = f"still waiting in the old store: {active / 'a.md'}, {active / 'b.md'}\n"
        assert err.endswith(waiting) == (command == "resolve")
        assert "old.md" not in err
    assert exclude_lines(repo) == 1
    assert files(repo / ".handoffs") == before
    assert not store.exists()


def test_a_store_git_cannot_judge_stops_before_anything_moves(repo, store, run, tmp_path):
    """`check-ignore` also exits 128 for a path beyond a symlink; that is not "nothing to ignore"."""
    (tmp_path / "elsewhere").mkdir()
    (repo / ".bc-agent").symlink_to(tmp_path / "elsewhere")
    waiting = handoff(repo / ".handoffs/active")
    code, _, err = run(repo, "resolve")
    assert code == 1
    assert "beyond a symbolic link" in err
    assert err.endswith(f"still waiting in the old store: {waiting}\n")
    assert list(files(repo / ".handoffs")) == ["active/a.md"]
    assert files(tmp_path / "elsewhere") == {}
    handoff(store / "active", "by-hand.md")
    assert "beyond a symbolic link" in json.loads(run(repo, "list")[1])["warning"]


def test_a_store_folder_that_cannot_be_made_names_what_still_waits(repo, run, ignored):
    (repo / ".bc-agent").write_text("a file")
    waiting = handoff(repo / ".handoffs/active")
    code, _, err = run(repo, "resolve")
    assert code == 1
    assert err.endswith(f"still waiting in the old store: {waiting}\n")
    assert waiting.exists()


def test_the_ignore_is_judged_in_the_main_checkout_not_the_sessions_branch(repo, store, run, tmp_path):
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", linked, "-b", "side")
    (linked / ".bc-agent").mkdir()
    (linked / ".bc-agent/.gitignore").write_text("handoffs/\n")
    commit(linked)
    handoff(repo / ".handoffs/active")
    assert run(linked, "resolve")[0] == 0
    assert exclude_lines(repo) == 1
    assert list(files(store)) == ["active/a.md"]
    assert git(repo, "status", "--porcelain") == ""


@pytest.fixture
def bare_worktree(repo, tmp_path):
    """A linked worktree of a bare repository: the folder holding the store is in no work tree."""
    base = tmp_path / "bare"
    base.mkdir()
    git(tmp_path, "clone", "-q", "--bare", repo, base / "project.git")
    git(base / "project.git", "worktree", "add", "-q", base / "tree", "main")
    return base / "tree"


@pytest.fixture
def submodule(repo, tmp_path):
    parent = tmp_path / "parent"
    parent.mkdir()
    git(parent, "init", "-q")
    git(parent, "-c", "protocol.file.allow=always", "submodule", "--quiet", "add", str(repo), "sub")
    return parent / "sub"


@pytest.mark.parametrize("kind", ["bare_worktree", "submodule"])
def test_beside_no_work_tree_there_is_nothing_to_ignore(kind, request, run):
    tree = request.getfixturevalue(kind)
    beside = Path(git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir")).parent
    exclude = Path(git(tree, "rev-parse", "--path-format=absolute", "--git-path", "info/exclude"))
    before = exclude.read_bytes()
    handoff(beside / ".handoffs/active")
    assert run(tree, "resolve")[0] == 0
    assert run(tree, "ensure-ignore")[0] == 0
    assert list(files(beside / ".bc-agent/handoffs")) == ["active/a.md"]
    assert exclude.read_bytes() == before


# List


@pytest.fixture
def listed(run):
    def call(folder, now=NOW):
        code, out, err = run(folder, "list", now=now)
        assert (code, err) == (0, "")
        return json.loads(out)
    return call


def only(listing):
    [entry] = listing["handoffs"]
    return entry


def item(checkout, folder, name="042-search"):
    path = checkout / "work" / folder / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# item\n")
    return path


def test_listing_an_absent_store_creates_nothing(repo, store, listed):
    before = files(repo)
    assert listed(repo) == {"store": str(store), "handoffs": []}
    assert files(repo) == before
    assert not (repo / ".bc-agent").exists()


def stamp(age):
    return (NOW - age).strftime("%Y-%m-%dT%H:%M:%SZ")


@pytest.mark.parametrize("created, age_days, reasons", [
    (stamp(timedelta()), 0, []),
    (stamp(7 * DAY), 7, []),
    (stamp(7 * DAY + timedelta(seconds=1)), 7, ["older than 7 days"]),
    (stamp(60 * DAY), 60, ["older than 7 days"]),
    ("2026-12-23T13:00:00+02:00", 0, []),
    (None, None, ["no created: date"]),
    ("yesterday", None, ["unreadable created: date"]),
    ("2026-13-45T09:00:00Z", None, ["unreadable created: date"]),
])
def test_a_handoff_is_fresh_through_exactly_seven_days(repo, store, listed, created, age_days, reasons):
    path = handoff(store / "active", created=created)
    (repo / ".git/info/exclude").write_text(IGNORE_LINE)
    assert only(listed(repo)) == {
        "path": str(path), "focus": "search", "goal": None, "work_item": None,
        "run_folder": None, "item_found_at": [], "age_days": age_days,
        "flag": "possibly stale" if reasons else "fresh", "reasons": reasons, "duplicate_of": []}


@pytest.fixture
def ignored(repo):
    (repo / ".git/info/exclude").write_text(IGNORE_LINE + "\n")


PLACES = {"nowhere": None, "drafts": "1-drafts", "shelved": "1-shelved", "ready": "1-ready", "active": "2-active",
          "done": "3-done/2026-12", "done, no month": "3-done", "dropped": "4-dropped/2026-12"}


def expected_reasons(*places):
    if any(place.startswith("done") for place in places):
        return ["item done"] + ["item dropped"] * ("dropped" in places)
    if "dropped" in places:
        return ["item dropped"]
    return ["item not found"] if set(places) == {"nowhere"} else []


@pytest.mark.parametrize("main_place", PLACES)
@pytest.mark.parametrize("linked_place", PLACES)
def test_either_checkout_can_say_done_and_only_both_can_say_missing(
        repo, store, listed, ignored, tmp_path, main_place, linked_place):
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", linked, "-b", "side")
    found = {str(item(checkout, PLACES[place])) for checkout, place in ((linked, linked_place), (repo, main_place))
             if PLACES[place]}
    handoff(store / "active", item="042-search")
    entry = only(listed(linked))
    assert entry["reasons"] == expected_reasons(main_place, linked_place)
    assert entry["flag"] == ("possibly stale" if entry["reasons"] else "fresh")
    assert set(entry["item_found_at"]) == found


def test_an_item_folder_counts_only_with_its_plan_and_only_by_its_exact_name(repo, store, listed, ignored):
    folder = repo / "work/2-active/042-search"
    (folder / "evidence").mkdir(parents=True)
    handoff(store / "active", item="042-search")
    assert only(listed(repo))["reasons"] == ["item not found"]
    (folder / "plan.md").write_text("# item\n")
    assert only(listed(repo))["reasons"] == []
    for other in ("042", "042-search-ranking", "../2-active/042-search"):
        handoff(store / "active", item=other)
        assert only(listed(repo))["reasons"] == ["item not found"]


def test_work_folders_follow_the_projects_table(repo, store, listed, ignored):
    # The two rows are copied from this repository's .bc-agent/AGENTS.md, with the paths changed.
    (repo / ".bc-agent").mkdir()
    (repo / ".bc-agent/AGENTS.md").write_text(
        "| Role | Path | Notes |\n| --- | --- | --- |\n"
        "| work-active | `plans/now/` | work in progress; several items may be active |\n"
        "| work-done | `plans/closed/` | finished work, always inside a `<year>-<month>/` folder such as `2026-03/` |\n")
    handoff(store / "active", item="042-search")
    place = repo / "plans/now/042-search.md"
    place.parent.mkdir(parents=True)
    place.write_text("# item\n")
    assert only(listed(repo))["flag"] == "fresh"
    closed = repo / "plans/closed/2026-12/042-search.md"
    closed.parent.mkdir(parents=True)
    place.rename(closed)
    assert only(listed(repo))["reasons"] == ["item done"]


def test_the_list_quotes_the_focus_and_only_the_first_line_of_the_goal(repo, store, listed, ignored):
    handoff(store / "active", text="> guard\n\n## Goal\n\nBlend match with recency.\nSecond line.\n\n## State\n\nStep 1 is done.")
    entry = only(listed(repo))
    assert (entry["focus"], entry["goal"]) == ("search", "Blend match with recency.")
    assert "Second line" not in json.dumps(entry) and "Step 1" not in json.dumps(entry)


def test_the_list_names_the_run_folder_so_a_reader_need_not_open_the_handoff(repo, store, listed, ignored):
    handoff(store / "active", run_folder="~/runs/2026-12-23-shop")
    assert only(listed(repo))["run_folder"] == "~/runs/2026-12-23-shop"


def test_goal_is_the_first_line_under_a_goal_heading_and_null_without_one(repo, store, listed, ignored):
    starts = ["", "no frontmatter here\n", "---\nfocus: never closed\n"]
    headings = {"# Goal": True, "## Goal": True, "## Goal and state": True, "Goal": False, "## Goals": False, "## State": False}
    under = {"Blend.": "Blend.", "\n  \nBlend.\nMore.": "Blend.", "- a step": "- a step", "#7 is the ticket": "#7 is the ticket",
             "": None, "\n\n": None, "\n## State\n\nStep 1 is done.": None, "### Detail\n\nMore.": None}
    (store / "active").mkdir(parents=True)
    expected = {}
    for number, (start, heading, text) in enumerate(itertools.product(starts, headings, under)):
        (store / f"active/{number}.md").write_text(f"{start}\n{heading}\n{text}")
        expected[f"{number}.md"] = (None, under[text] if headings[heading] else None)
    assert {Path(entry["path"]).name: (entry["focus"], entry["goal"]) for entry in listed(repo)["handoffs"]} == expected


def test_a_goal_line_is_cut_at_200_characters_ending_in_an_ellipsis(repo, store, listed, ignored):
    line = "".join(itertools.islice(itertools.cycle("aé—b7"), 450))
    lengths = [*range(1, 402), 450]
    for length in lengths:
        handoff(store / "active", f"{length}.md", text=f"## Goal\n\n{line[:length]}")
    goals = {int(Path(entry["path"]).stem): entry["goal"] for entry in listed(repo)["handoffs"]}
    assert goals == {length: line[:length] if length <= 200 else line[:199] + "…" for length in lengths}


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads every file")
def test_an_unreadable_handoff_stops_the_listing_and_undecodable_bytes_do_not(repo, store, run, listed, ignored):
    path = handoff(store / "active")
    path.write_bytes(path.read_bytes() + b"## Goal\nCaf\xe9 page\n")
    assert only(listed(repo))["goal"] == "Caf\ufffd page"
    path.chmod(0)
    code, out, err = run(repo, "list")
    assert (code, out) == (1, "")
    assert err.startswith("stopped: ") and str(path) in err


def test_only_fresh_handoffs_for_one_item_are_marked_as_duplicates(repo, store, listed, ignored):
    item(repo, "2-active")
    item(repo, "2-active", "043-other")
    pair = [str(handoff(store / "active", name, item="042-search")) for name in ("a.md", "b.md")]
    handoff(store / "active", "old.md", item="042-search", created="2026-11-01T09:00:00Z")
    handoff(store / "active", "other.md", item="043-other")
    for name in ("untagged-1.md", "untagged-2.md"):
        handoff(store / "active", name)
    handoff(store / "consumed", "gone.md", item="042-search")
    marks = {Path(entry["path"]).name: entry["duplicate_of"] for entry in listed(repo)["handoffs"]}
    assert marks == {"a.md": [pair[1]], "b.md": [pair[0]], "old.md": [], "other.md": [],
                     "untagged-1.md": [], "untagged-2.md": []}


def test_an_unignored_store_is_listed_with_a_warning_and_left_unchanged(repo, store, listed):
    handoff(store / "active")
    before = files(repo)
    listing = listed(repo)
    assert only(listing)["flag"] == "fresh"
    assert "ensure-ignore" in listing["warning"]
    assert files(repo) == before


@pytest.mark.parametrize("kind", ["bare_worktree", "submodule"])
def test_beside_no_work_tree_only_the_sessions_checkout_decides_the_item(kind, request, listed):
    tree = request.getfixturevalue(kind)
    beside = Path(git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir")).parent
    handoff(beside / ".bc-agent/handoffs/active", item="042-search")
    item(beside, "3-done/2026-12")
    active = item(tree, "2-active")
    listing = listed(tree)
    assert "warning" not in listing
    assert (only(listing)["flag"], only(listing)["item_found_at"]) == ("fresh", [str(active)])


def test_outside_git_the_folder_decides_the_item_and_an_old_key_store_is_only_named(tmp_path, run, listed):
    folder = tmp_path / "manual"
    done = item(folder, "3-done/2026-12")
    old = handoff(tmp_path / "home/.agent-handoffs/manual/active", "old.md")
    store = Path(run(folder, "resolve")[1].splitlines()[0].removeprefix("Store: "))
    assert run(folder, "ensure-ignore")[0] == 0
    assert not store.exists()
    handoff(store / "active", item="042-search")
    listing = listed(folder)
    assert (only(listing)["reasons"], only(listing)["item_found_at"]) == (["item done"], [str(done)])
    assert listing["old_key_files"] == [str(old)]
    assert "warning" not in listing
    assert old.exists()


# Consume and retire


@pytest.mark.parametrize("command", ["consume", "retire"])
def test_a_claim_ignores_the_store_then_refreshes_the_time_then_moves(repo, store, run, monkeypatch, command):
    path = handoff(store / "active")
    text = path.read_bytes()
    os.utime(path, (1000, 1000))
    at_move = []
    rename = os.rename

    def watched(src, dst, **kwargs):
        ignored = subprocess.run(["git", "-C", repo, "check-ignore", "-q", dst]).returncode == 0
        at_move.append((ignored, os.stat(src).st_mtime))
        return rename(src, dst, **kwargs)

    monkeypatch.setattr(os, "rename", watched)
    code, out, _ = run(repo, command, path)
    moved = store / "consumed/a.md"
    assert (code, out) == (0, f"{command}d: {moved}\n")
    assert at_move == [(True, NOW.timestamp())]
    assert files(store) == {"consumed/a.md": text}


def test_a_handoff_that_turned_stale_since_the_listing_needs_the_owners_choice(repo, store, run, listed, ignored):
    path = handoff(store / "active", item="042-search")
    active = item(repo, "2-active")
    assert only(listed(repo))["flag"] == "fresh"
    done = repo / "work/3-done/2026-12"
    done.mkdir(parents=True)
    active.rename(done / active.name)
    before = files(store)
    code, out, err = run(repo, "consume", path)
    assert (code, out) == (1, "")
    assert err.startswith("stopped: possibly stale (item done)")
    assert files(store) == before
    assert run(repo, "consume", path, "--owner-chose")[0] == 0
    assert list(files(store)) == ["consumed/a.md"]


def test_retiring_a_stale_handoff_needs_no_second_choice(repo, store, run):
    path = handoff(store / "active", created=None)
    assert run(repo, "retire", path.name)[0] == 0
    assert list(files(store)) == ["consumed/a.md"]


@pytest.mark.parametrize("command", ["consume", "retire"])
def test_an_occupied_name_in_consumed_is_refused_with_both_paths(repo, store, run, command):
    waiting = handoff(store / "active", text="waiting")
    old = handoff(store / "consumed", text="old")
    before = files(store)
    code, _, err = run(repo, command, waiting)
    assert code == 1
    assert "name is taken" in err and str(waiting) in err and str(old) in err
    assert files(store) == before


@pytest.mark.parametrize("command", ["consume", "retire"])
def test_a_handoff_taken_between_the_check_and_the_move_is_claimed(repo, store, run, rival, command):
    path = handoff(store / "active", text="mine")
    (store / "consumed").mkdir()
    rival(f"mv '{path}' '{store}/consumed/' 2>/dev/null")
    code, out, err = run(repo, command, path)
    assert (code, out) == (1, "")
    assert err.startswith("stopped: claimed by another session")
    assert list(files(store)) == ["consumed/a.md"]


@pytest.mark.parametrize("taken_to", ["consumed", "elsewhere"])
def test_a_handoff_taken_between_the_refresh_and_the_move_is_claimed(repo, store, run, monkeypatch, taken_to):
    path = handoff(store / "active")
    (store / taken_to).mkdir()
    utime = os.utime

    def rival_moves_next(target, times, **kwargs):
        utime(target, times, **kwargs)
        os.rename(target, store / taken_to / "a.md")

    monkeypatch.setattr(os, "utime", rival_moves_next)
    code, out, err = run(repo, "consume", path)
    assert (code, out) == (1, "")
    assert err.startswith("stopped: claimed by another session")
    assert list(files(store)) == [f"{taken_to}/a.md"]


def test_one_of_many_sessions_consuming_at_once_wins(repo, store):
    path = handoff(store / "active", created=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    text = path.read_bytes()
    results = parallel(repo, 8, "consume", path)
    assert sorted(code for _, _, code in results) == [0] + [1] * 7
    assert all(err.startswith("stopped: claimed by another session") for _, err, code in results if code)
    assert files(store) == {"consumed/a.md": text}


@pytest.mark.parametrize("command", ["consume", "retire"])
def test_a_claim_stops_when_consumed_cannot_be_ignored(repo, store, run, command):
    (repo / ".gitignore").write_text("!.bc-agent/\n!.bc-agent/**\n")
    path = handoff(store / "active")
    code, _, err = run(repo, command, path)
    assert code == 1
    assert err.startswith("stopped: git still does not ignore")
    assert list(files(store)) == ["active/a.md"]


def test_a_claim_beside_a_bare_repository_succeeds(bare_worktree, run):
    active = bare_worktree.parent / ".bc-agent/handoffs/active"
    assert run(bare_worktree, "consume", handoff(active))[0] == 0
    assert list(files(active.parent)) == ["consumed/a.md"]


def test_a_claim_refuses_files_outside_the_waiting_folder(repo, store, run):
    outside = handoff(repo / "docs")
    consumed = handoff(store / "consumed", "old.md")
    for path in (outside, consumed, "../consumed/old.md"):
        code, _, err = run(repo, "retire", path)
        assert (code, "is not in" in err) == (1, True)
    assert outside.exists() and consumed.exists()


def test_an_old_key_handoff_is_claimed_in_its_own_store(tmp_path, run):
    folder = tmp_path / "manual"
    folder.mkdir()
    old = tmp_path / "home/.agent-handoffs/manual"
    path = handoff(old / "active")
    assert run(folder, "consume", path)[0] == 0
    assert list(files(tmp_path / "home/.agent-handoffs")) == ["manual/consumed/a.md"]


# Prune


def test_prune_deletes_only_consumed_files_older_than_ninety_days(repo, store, run):
    ages = {"active/old.md": 400 * DAY, "consumed/at-90.md": 90 * DAY,
            "consumed/past-90.md": 90 * DAY + timedelta(seconds=1), "consumed/recent.md": DAY}
    for name, age in ages.items():
        path = handoff((store / name).parent, Path(name).name, created="2025-01-01T00:00:00Z")
        os.utime(path, ((NOW - age).timestamp(),) * 2)
    assert run(repo, "prune")[:2] == (0, "Pruned 1 consumed handoff(s) older than 90 days\n")
    assert set(files(store)) == set(ages) - {"consumed/past-90.md"}


def test_prune_counts_from_the_day_a_handoff_was_consumed(repo, store, run):
    path = handoff(store / "active", created="2025-01-01T00:00:00Z")
    os.utime(path, (1000, 1000))
    assert run(repo, "consume", path, "--owner-chose")[0] == 0
    for days, left in ((0, 1), (90, 1), (91, 0)):
        assert run(repo, "prune", now=NOW + days * DAY)[0] == 0
        assert len(files(store)) == left


def test_neither_resolving_nor_listing_prunes(repo, store, run, listed, ignored):
    old = handoff(store / "consumed")
    os.utime(old, (1000, 1000))
    assert run(repo, "resolve")[0] == 0
    assert listed(repo)["handoffs"] == []
    assert old.exists()


def test_pruning_an_absent_store_creates_nothing(repo, run):
    assert run(repo, "prune")[0] == 0
    assert not (repo / ".bc-agent").exists()
