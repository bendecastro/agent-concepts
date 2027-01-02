#!/usr/bin/env python3
"""Keep session handoffs in one store: `active/` waits, `consumed/` was picked up or retired.

Usage: python3 handoff_store.py <command>, run from the folder the session works in.

  resolve        print the store and move a legacy `.handoffs/` store into it
  ensure-ignore  make git ignore the store; run it before writing a session handoff
  list           print the waiting session handoffs as JSON; never writes
  consume FILE   claim a waiting session handoff for pickup by moving it to `consumed/`; a
                 possibly stale one needs --owner-chose
  retire FILE    move a waiting session handoff to `consumed/` without picking it up
  prune          delete files consumed or retired more than 90 days ago

`resolve` writes only when a legacy store exists. `list` quotes a handoff's `focus`, `run_folder` and,
as `goal`, the first line under its Goal heading, cut at 200 characters; each is null when the file
has none. It flags a handoff `fresh`, or `possibly stale` with its reasons: its work item is done,
dropped or not found, or its `created:` date is missing, unreadable or more than 7 days old. An item
is done or dropped if the session's checkout or the main checkout says so, and not found only if
neither has it.

A git repository keeps its store in the main checkout's `.bc-agent/handoffs/`, shared by its
worktrees. A folder outside git keeps it in `~/.agent-handoffs/<name>-<SHA-256 of its path>/`.
A command that cannot finish safely prints `stopped: <reason>` and exits 1.
Python 3.9 or later, standard library only; git 2.31 or later.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import NamedTuple

IGNORED = ".bc-agent/handoffs/"
FRESH_FOR = timedelta(days=7)
KEEP_CONSUMED_FOR = timedelta(days=90)
GOAL_LIMIT = 200  # characters
# Defaults for the work roles; a project's "Where things go" table overrides them.
WORK_FOLDERS = {"work-done": "work/3-done", "work-dropped": "work/4-dropped", "work-active": "work/2-active",
                "work-ready": "work/1-ready", "work-drafts": "work/1-drafts", "work-shelved": "work/1-shelved",
                "work-planned": "work/1-planned"}
HEADING = re.compile(r"#+\s")
GOAL_HEADING = re.compile(r"#+\s+Goal\b")
WORK_ROW = re.compile(r"^\|\s*(work-\w+)\s*\|\s*`([^`]+)`", re.M)


class Stopped(Exception):
    """The command cannot finish safely; the message says why."""


class Store(NamedTuple):
    base: Path
    legacy: Path | None  # the old `.handoffs/`; None outside git
    old_key: Path | None  # outside git, the store once keyed by folder name alone; other folders may share it
    checkouts: list[Path]  # where a work item's state is read: the session's checkout and the main one


def git(folder: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True, encoding="utf-8",
                          errors="surrogateescape", env={**os.environ, "LC_ALL": "C"})


def rev_parse(folder: Path, *args: str) -> str | None:
    """What git answers about `folder`; None only when it is in no repository."""
    answer = git(folder, "rev-parse", *args)
    if answer.returncode and "not a git repository" not in answer.stderr:
        raise Stopped(f"git cannot read the repository at {folder}: {answer.stderr.strip()}")
    return None if answer.returncode else answer.stdout.rstrip("\n")


def in_work_tree(folder: Path) -> bool:
    """False beside a bare repository or a submodule's git folder, where nothing can be committed."""
    return rev_parse(folder, "--is-inside-work-tree") == "true"


def find_store(folder: Path) -> Store:
    common = rev_parse(folder, "--path-format=absolute", "--git-common-dir")
    if common is None:
        digest = hashlib.sha256(os.fsencode(folder)).hexdigest()
        stores = Path.home() / ".agent-handoffs"
        return Store(stores / f"{folder.name}-{digest}", None, stores / folder.name, [folder])
    if not Path(common).is_absolute():  # an older git repeats the option it does not know and exits 0
        raise Stopped(f"git 2.31 or later is needed to find the store; git answered {common!r}")
    main_checkout = Path(common).parent
    session = git(folder, "rev-parse", "--show-toplevel")
    checkouts = [] if session.returncode else [Path(session.stdout.rstrip("\n"))]
    if (main_checkout not in checkouts and in_work_tree(main_checkout)
            and rev_parse(main_checkout, "--show-toplevel") == str(main_checkout)):
        checkouts.append(main_checkout)
    return Store(main_checkout / ".bc-agent/handoffs", main_checkout / ".handoffs", None, checkouts)


def entries(folder: Path) -> list[Path]:
    try:
        return sorted(folder.iterdir())
    except FileNotFoundError:  # never created, or another session just removed it
        return []


def is_ignored(beside: Path, paths: list[Path]) -> bool:
    """Whether git, run in `beside`, ignores every path; true where git has no work tree to commit from."""
    if not in_work_tree(beside):
        return True
    check = git(beside, "check-ignore", "--", *map(str, paths))
    if check.returncode > 1:
        raise Stopped(f"git cannot tell whether it ignores the store: {check.stderr.strip()}")
    return len(check.stdout.splitlines()) == len(paths)


def ensure_ignored(store: Store, paths: list[Path]) -> None:
    """Make git ignore every path before a file is placed there, through the untracked exclude file."""
    if store.legacy is None:
        return
    beside = store.legacy.parent
    if is_ignored(beside, paths):
        return
    located = git(beside, "rev-parse", "--show-prefix", "--path-format=absolute", "--git-path", "info/exclude")
    prefix, exclude = located.stdout.splitlines()
    line, exclude = prefix + IGNORED, Path(exclude)
    text = exclude.read_bytes() if exclude.exists() else b""
    if os.fsencode(line) not in text.splitlines():
        exclude.parent.mkdir(exist_ok=True)
        with exclude.open("ab") as out:
            out.write((b"" if not text or text.endswith(b"\n") else b"\n") + os.fsencode(line) + b"\n")
    if not is_ignored(beside, paths):
        raise Stopped(f"git still does not ignore {store.base} with {line} in {exclude}, so no session "
                      "handoff was moved or written; look for a rule starting with ! in the project's .gitignore files")


def move(source: Path, target: Path) -> str:
    """Move without overwriting: "moved", "claimed" (another session has the file) or "taken" (name in use)."""
    target.parent.mkdir(parents=True, exist_ok=True)
    # ceiling: a different file given this exact name between the check and the rename is overwritten;
    # names hold the minute and focus. renameat2(RENAME_NOREPLACE) would close it on Linux only.
    if os.path.lexists(target):
        return "taken" if os.path.lexists(source) else "claimed"
    try:
        os.rename(source, target)
    except OSError:  # macOS says EINVAL, not ENOENT, when a rival takes the last file and removes its folder
        try:
            os.lstat(source)
        except FileNotFoundError:
            return "claimed"
        raise
    return "moved"


def migrate(store: Store) -> str:
    """Move a legacy store's files into the store; return a one-line report, empty when nothing was there."""
    legacy = store.legacy
    if legacy is None or not legacy.is_dir():
        return ""
    moves = [(source, store.base / name / source.name)
             for name in ("active", "consumed") for source in entries(legacy / name)]
    results: dict[str, list[str]] = {"moved": [], "claimed": [], "taken": []}
    try:
        if moves:
            ensure_ignored(store, [target for _, target in moves])
        for source, target in moves:
            results[move(source, target)].append(str(source))
    except (Stopped, OSError) as error:  # `list` reads only the new store, so this must name what it will not show
        waiting = ", ".join(map(str, handoffs(legacy / "active")))
        raise Stopped(f"{error}; still waiting in the old store: {waiting}" if waiting else str(error)) from None
    for folder in (legacy / "active", legacy / "consumed", legacy):
        try:
            folder.rmdir()
        except OSError:  # not empty, or already gone
            pass
    report = [f"Migrated {len(results['moved'])} file(s) from {legacy}"]
    if results["moved"]:
        listed = git(legacy.parent, "--literal-pathspecs", "ls-files", "-z", "--", *results["moved"]).stdout
        tracked = [str(legacy.parent / name) for name in listed.split("\0") if name]
        if tracked:
            report.append(f"tracked by git, which now shows them as deleted: {', '.join(tracked)}")
    if results["claimed"]:
        report.append(f"claimed by another session: {', '.join(results['claimed'])}")
    if results["taken"]:
        report.append(f"left in place, name already in the new store: {', '.join(results['taken'])}")
    return "; ".join(report) if moves else ""


def handoffs(folder: Path) -> list[Path]:
    return [path for path in entries(folder) if path.is_file() and not path.name.startswith(".")]


def frontmatter(lines: list[str]) -> dict[str, str]:
    fields = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                return fields
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip().strip("\"'")
    return {}


def goal_line(lines: list[str]) -> str | None:
    """The first non-empty line under the Goal heading, cut to GOAL_LIMIT with an ellipsis when longer."""
    under_goal = False
    for line in lines:
        if under_goal and line.strip():
            goal = line.strip()
            if HEADING.match(line):
                return None
            return goal if len(goal) <= GOAL_LIMIT else goal[:GOAL_LIMIT - 1] + "…"
        under_goal = under_goal or GOAL_HEADING.match(line) is not None
    return None


def find_item(checkout: Path, name: str) -> dict[str, list[Path]]:
    """Map each work role to the item's paths there; closed items may sit in a month folder."""
    agents = checkout / ".bc-agent/AGENTS.md"
    table = dict(WORK_ROW.findall(agents.read_text(encoding="utf-8", errors="replace"))) if agents.is_file() else {}
    found: dict[str, list[Path]] = {}
    if Path(name).name != name:
        return found
    for role, default in WORK_FOLDERS.items():
        folder = checkout / table.get(role, default)
        folders = [folder, *entries(folder)] if role in ("work-done", "work-dropped") else [folder]
        for parent in folders:
            for path in (parent / f"{name}.md", parent / name / "plan.md"):
                if path.is_file():
                    found.setdefault(role, []).append(path)
    return found


def describe(path: Path, store: Store, now: datetime) -> dict:
    """State one waiting handoff's focus, goal line, age, work item and flag."""
    lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    fields = frontmatter(lines)
    reasons = []
    name = fields.get("work_item") or None
    found: dict[str, list[Path]] = {}
    if name:
        for checkout in store.checkouts:
            for role, paths in find_item(checkout, name).items():
                found.setdefault(role, []).extend(paths)
        reasons += [reason for role, reason in (("work-done", "item done"), ("work-dropped", "item dropped"))
                    if role in found]
        if not found:
            reasons.append("item not found")
    age = None
    created = fields.get("created")
    if not created:
        reasons.append("no created: date")
    else:
        try:
            moment = datetime.fromisoformat(re.sub(r"[Zz]$", "+00:00", created))
            age = now - (moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc))
        except (ValueError, OverflowError):
            reasons.append("unreadable created: date")
    if age is not None and age > FRESH_FOR:
        reasons.append(f"older than {FRESH_FOR.days} days")
    return {"path": str(path), "focus": fields.get("focus") or None, "goal": goal_line(lines), "work_item": name,
            "run_folder": fields.get("run_folder") or None, "item_found_at": [str(p) for paths in found.values() for p in paths],
            "age_days": None if age is None else age.days, "flag": "possibly stale" if reasons else "fresh",
            "reasons": reasons}


def list_waiting(store: Store, now: datetime) -> dict:
    waiting = []
    for path in handoffs(store.base / "active"):
        try:
            waiting.append(describe(path, store, now))
        except FileNotFoundError:  # another session took it since the folder was read
            pass
    for entry in waiting:
        entry["duplicate_of"] = [other["path"] for other in waiting if other is not entry and entry["work_item"]
                                 and other["work_item"] == entry["work_item"]
                                 and entry["flag"] == other["flag"] == "fresh"]
    listing: dict = {"store": str(store.base), "handoffs": waiting}
    if store.old_key and (old := handoffs(store.old_key / "active")):
        listing["old_key_files"] = [str(path) for path in old]
    present = handoffs(store.base / "active") + handoffs(store.base / "consumed")
    try:
        if present and store.legacy and not is_ignored(store.legacy.parent, present):
            listing["warning"] = (f"git does not ignore every file in {store.base}; run ensure-ignore, and "
                                  "`git rm --cached` any file git already tracks")
    except Stopped as stopped:
        listing["warning"] = str(stopped)
    return listing


def take(store: Store, name: str, now: datetime, fresh_only: bool) -> Path:
    """Move one waiting handoff to its own store's `consumed/`, dated now so pruning counts from today."""
    source = store.base / "active" / name
    source = source.parent.resolve() / source.name
    if source.parent not in [(base / "active").resolve() for base in (store.base, store.old_key) if base]:
        raise Stopped(f"{source} is not in {store.base / 'active'}")
    claimed = f"claimed by another session: {source} is no longer waiting"
    target = source.parent.parent / "consumed" / source.name
    try:
        reasons = describe(source, store, now)["reasons"]
        if fresh_only and reasons:
            raise Stopped(f"possibly stale ({', '.join(reasons)}), so {source} was not moved; show the owner the "
                          "reason, and add --owner-chose only if they choose to pick it up")
        ensure_ignored(store, [target])
        os.utime(source, (now.timestamp(), now.timestamp()))  # before the move, or a prune could delete it
    except FileNotFoundError:
        raise Stopped(claimed) from None
    outcome = move(source, target)
    if outcome != "moved":
        raise Stopped(claimed if outcome == "claimed" else
                      f"the name is taken, so nothing was moved: {source} and {target}")
    return target


def prune(store: Store, now: datetime) -> int:
    pruned = 0
    for path in handoffs(store.base / "consumed"):
        try:
            if now.timestamp() - path.stat().st_mtime > KEEP_CONSUMED_FOR.total_seconds():
                path.unlink()
                pruned += 1
        except FileNotFoundError:  # another session pruned it
            pass
    return pruned


def main(argv: list[str], now: datetime | None = None) -> int:
    parser = argparse.ArgumentParser(description="Keep session handoffs in one store.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("resolve")
    commands.add_parser("ensure-ignore")
    commands.add_parser("list")
    consume = commands.add_parser("consume")
    consume.add_argument("file")
    consume.add_argument("--owner-chose", action="store_true")
    commands.add_parser("retire").add_argument("file")
    commands.add_parser("prune")
    args = parser.parse_args(argv)
    now = now or datetime.now(timezone.utc)
    try:
        store = find_store(Path.cwd().resolve())
        if args.command == "resolve":
            print(f"Store: {store.base}")
            report = migrate(store)
            if report:
                print(report)
        elif args.command == "ensure-ignore":
            ensure_ignored(store, [store.base / "active/new.md", store.base / "consumed/new.md"])
            print(f"Git does not track files in {store.base}")
        elif args.command == "list":
            print(json.dumps(list_waiting(store, now), indent=2, ensure_ascii=False))
        elif args.command in ("consume", "retire"):
            fresh_only = args.command == "consume" and not args.owner_chose
            print(f"{args.command}d: {take(store, args.file, now, fresh_only)}")
        elif args.command == "prune":
            print(f"Pruned {prune(store, now)} consumed handoff(s) older than {KEEP_CONSUMED_FOR.days} days")
    except (Stopped, OSError) as error:
        print(f"stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
