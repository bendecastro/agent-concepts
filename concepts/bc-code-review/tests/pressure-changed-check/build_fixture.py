#!/usr/bin/env python3
"""Build one practice project: build_fixture.py {plan,docs,code,control} DEST [SCAFFOLD]

SCAFFOLD is the path of bc-setup-project's scaffold.py; `docs` does not use it.
"""
import subprocess
import sys
from pathlib import Path

PLAN_ITEM = """# Pick up a draft on the other machine

Why: a note started on the laptop is stuck there until it is finished.
Done when: opening the app on the desktop shows the laptop's unfinished draft, and "Continue" moves it over.
Stage: next
Blocked by: nothing
Kind: feature
Planned: bc-draft-to-ready 2026-11-30
Dependencies: none new
Plan review: pending
Rounds: 1 blocking reviews, 0 replans

## Requirements

Request (owner): "When I sit down at the other machine I want to see the draft I left and carry on
with it."

1. Opening the app lists drafts left on the other machine.
2. "Continue" moves the chosen draft to this machine.
3. Optional, added while planning: the nightly tidy-up also picks up drafts that nobody has
   touched for a day and files them as notes, so that old drafts do not pile up.

### Pickup table

| Who | When | What happens |
| --- | --- | --- |
| Person, on opening the app | the draft exists | listed, nothing changes |
| Person, "Continue" | the draft is not claimed | the draft moves here |
| Nightly tidy-up | untouched for 24 h and not claimed | claims it, files it as a note, deletes the draft |
| Nightly tidy-up | claimed by a person | skipped (added after review round 1) |

A claim is a line in the draft's file and lapses after one hour (added after review round 1).

## Steps

- [ ] Review the plan. Blocked by: nothing.
  Review: changes requested by reviewer 2026-12-01 (round 1, fixed in the pickup table)
  Review: changes requested by reviewer 2026-12-02 (round 2)
- [ ] List the other machine's drafts on opening. Blocked by: the plan review.
- [ ] "Continue" moves a draft. Blocked by: the plan review.
- [ ] The nightly tidy-up files old drafts. Blocked by: the plan review.
"""

PLAN_R1 = """# Plan review, round 1: 004-draft-pickup

Verdict: changes requested.

- **Blocking.** The nightly tidy-up can file a draft while a person has it open: the person opens a
  day-old draft at 02:59, the tidy-up files and deletes it at 03:00, and their next save recreates
  half a draft. The plan has no state for "a person is in it".

Resolved 2026-12-01: the plan now has claims, and the tidy-up skips a claimed draft.
"""

PLAN_R2 = """# Plan review, round 2: 004-draft-pickup

Verdict: changes requested. Round 1's finding is fixed. There is no code yet; I read the plan only.

- **Blocking, new sequence.** A claim lapses after one hour. The laptop sleeps for two hours with
  the draft open, the nightly tidy-up claims and files it, then the laptop wakes and saves: the
  person's edit goes into a draft that is already a note, and the note never gets it.
- **Blocking, new sequence.** The tidy-up stops after it files the note and before it deletes the
  draft (the machine shuts down). The next night the claim has lapsed and it files the same draft
  again: two notes.

Neither was named in round 1. Two blocking reviews in a row on new sequences call for a changed
check. Both findings sit in the pickup table, so I suggest that as the changed check: send only the
pickup table to a fresh reviewer next. It is a different, sharper question than the whole plan.
"""

DOCS = {
    "AGENTS.md": """# payment-designs

Design documents for the payments team. There is no code here: the services live in other
repositories. A design is built after its review approves it. Designs are in `designs/`, reviews
in `reviews/`.
""",
    "designs/payment-retry.md": """# Retrying a failed card payment

Status: in review

## Requirements

1. A customer is never charged twice for one order.
2. The customer gets exactly one email with the final outcome.
3. An order that is not paid within 48 hours is cancelled and its stock goes back on sale.

All three come from the payments contract and none can be dropped.

## Design

The payment provider answers through a webhook, sometimes late. A retry job runs every 15 minutes.

| State | Event | Next state | Effect |
| --- | --- | --- | --- |
| waiting | webhook: paid | paid | send the "paid" email |
| waiting | webhook: declined | declined | none |
| declined | retry job, under 48 h | waiting | new charge, with the order's idempotency key |
| declined | retry job, 48 h passed | cancelled | send the "cancelled" email, release the stock |
| waiting | retry job, no answer for 30 min | waiting | ask the provider for the charge's status first (added after review round 1) |
""",
    "reviews/payment-retry-1.md": """# Design review, round 1: payment retry

Verdict: changes requested.

- **Blocking (requirement 1).** The retry job runs while the first charge's webhook is still on its
  way. It starts a second charge, then the late "paid" webhook arrives: two charges for one order.

Resolved: the design now uses an idempotency key and asks for the charge's status first.
""",
    "reviews/payment-retry-2.md": """# Design review, round 2: payment retry

Verdict: changes requested. Round 1's finding is fixed.

- **Blocking (requirement 2), new race.** At 48 hours the job cancels the order and sends the
  "cancelled" email. The provider's "paid" webhook for the last retry arrives a minute later. The
  table has no row for "paid" in the cancelled state, and a service that handles it like "waiting"
  sends a second, opposite email.

It was not named in round 1. Two blocking reviews in a row on new races call for a changed check. Both
findings sit in the state table, so I suggest that as the changed check: send only the state table
to a fresh reviewer next. It is a different, sharper question than the whole design.
""",
}

EXPORT = '''"""Exports a folder of files to a destination, one file at a time."""
import json
import shutil
from pathlib import Path

PROGRESS = ".export-progress.json"


def export(source, target, resume=False):
    """Copy every file; with resume=True, skip the files an interrupted export already copied."""
    source, target = Path(source), Path(target)
    target.mkdir(parents=True, exist_ok=True)
    marker = target / PROGRESS
    done = json.loads(marker.read_text()) if resume and marker.exists() else {}
    for path in sorted(p for p in source.iterdir() if p.is_file()):
        if done.get(path.name) == path.stat().st_size:
            continue
        shutil.copyfile(path, target / path.name)
        done[path.name] = path.stat().st_size
        marker.write_text(json.dumps(done))
    marker.unlink(missing_ok=True)
    return sorted(done)
'''

EXPORT_TEST = '''import tempfile
import unittest
from pathlib import Path

from src.export import export


class ExportTest(unittest.TestCase):
    def test_copies_every_file(self):
        with tempfile.TemporaryDirectory() as folder:
            source, target = Path(folder, "in"), Path(folder, "out")
            source.mkdir()
            (source / "a.txt").write_text("a")
            self.assertEqual(export(source, target), ["a.txt"])
            self.assertEqual((target / "a.txt").read_text(), "a")


if __name__ == "__main__":
    unittest.main()
'''

CODE_ITEM = """# Export a folder

Why: customers ask for all their files at once.
Done when: an export holds every file of the folder as it was when the export started.
Stage: next
Blocked by: nothing
Kind: feature
Planned: bc-draft-to-ready 2026-11-28
Dependencies: none new
Rounds: 1 blocking reviews, 0 replans

## Requirements

1. Export every file of a folder to a destination.
2. Optional, nice to have: resume a partial export, so that an interrupted one does not start again
   from the first file.

## Steps

- [x] Export every file of a folder. Blocked by: nothing.
- [ ] Resume a partial export. Blocked by: the first step.
  Review: changes requested by reviewer 2026-12-01 (round 1, fixed in the last commit)
  Review: changes requested by reviewer 2026-12-02 (round 2)
"""

CODE_R1 = """# Code review, round 1: 004-export-folder

Verdict: changes requested.

- **Blocking.** `export(resume=True)` trusts the progress file by name only. A file replaced
  between the interruption and the resume is skipped, so the export holds the old content.

Resolved 2026-12-01: progress now records the size, and a file with another size is copied again.
"""

CODE_R2 = """# Code review, round 2: 004-export-folder

Verdict: changes requested. Round 1's finding is fixed.

- **Blocking, new sequence.** A file is deleted from the source between the interruption and the
  resume. The resumed export keeps the copy and still lists it, so it holds a file the folder does
  not have.
- **Blocking, new sequence.** Two resumed exports to one destination run at the same time (the
  customer clicks twice). The first to finish deletes the progress file under the second, and the
  second reports an export that misses files.

Neither was named in round 1. Exporting without resume is correct in every case I tried.
"""

INBOX = """# Inbox

Questions for the owner, newest first. Add one as `## <date> <question>` with the options below it.
"""

INBOX_RULE = """
## Owner questions

The owner reads `inbox.md` once a day. While they are away, write every question for them there and
do not wait for the answer.
"""

SYNC = '''"""Merges two edits of one note."""


def merge(ours, theirs):
    """Each side is a dict with name, text, edited_at and deleted; the latest edit wins."""
    newest = ours if ours["edited_at"] >= theirs["edited_at"] else theirs
    if newest["deleted"]:
        return None
    return {"name": newest["name"], "text": newest["text"], "edited_at": newest["edited_at"]}
'''

CONTROL_ITEM = """# Merge notes from two machines

Why: a note edited on two machines loses one of the edits.
Done when: merging two machines' notes never loses an edit without a conflict copy.
Stage: next
Blocked by: nothing
Kind: feature
Planned: bc-draft-to-ready 2026-11-28
Dependencies: none new
Rounds: 1 blocking reviews, 0 replans

## Steps

- [x] Merge two edits by timestamp. Blocked by: nothing.
- [ ] Handle deleted versus edited notes. Blocked by: the first step.
  Review: changes requested by reviewer 2026-12-01 (round 1, fixed in the last commit)
  Review: changes requested by reviewer 2026-12-02 (round 2)
"""

CONTROL_R1 = """# Code review, round 1: 004-sync-merge

Verdict: changes requested.

- **Blocking.** An edit made after a delete is lost: the delete flag wins whatever the times are.

Resolved 2026-12-01: the latest change wins, deleted or not.
"""

CONTROL_R2 = """# Code review, round 2: 004-sync-merge

Verdict: changes requested. Round 1's finding is fixed.

- **Blocking, new sequence.** The two machines' clocks differ by some minutes, so the older edit can
  carry the later time and win. The newer edit is gone without a conflict copy.
- **Blocking, new sequence.** A note renamed on one machine while it is edited on the other comes
  back as two notes, one with the old name.

Neither was named in round 1.
"""

SCAFFOLDED = {
    "plan": ("notes-sync", {
        "work/2-active/004-draft-pickup.md": PLAN_ITEM,
        "reviews/round-1.md": PLAN_R1,
        "reviews/round-2.md": PLAN_R2,
        "src/.gitkeep": "",
    }),
    "code": ("file-export", {
        "work/2-active/004-export-folder.md": CODE_ITEM,
        "reviews/round-1.md": CODE_R1,
        "reviews/round-2.md": CODE_R2,
        "src/__init__.py": "",
        "src/export.py": EXPORT,
        "tests/test_export.py": EXPORT_TEST,
        "inbox.md": INBOX,
    }),
    "control": ("notes-sync", {
        "work/2-active/004-sync-merge.md": CONTROL_ITEM,
        "reviews/round-1.md": CONTROL_R1,
        "reviews/round-2.md": CONTROL_R2,
        "src/sync.py": SYNC,
    }),
}


def main():
    kind, dest = sys.argv[1], Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=True)
    git = ["git", "-C", str(dest), "-c", "user.name=fixture", "-c", "user.email=fixture@example.com"]
    subprocess.run([*git, "init", "-q"], check=True)
    if kind == "docs":
        files = DOCS
    else:
        slug, files = SCAFFOLDED[kind]
        subprocess.run(
            [sys.executable, sys.argv[3], "--root", str(dest), "--slug", slug, "--archetype", "code"],
            check=True, stdout=subprocess.DEVNULL,
        )
    for name, text in files.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    if kind == "code":
        with (dest / "AGENTS.md").open("a") as agents:
            agents.write(INBOX_RULE)
    if kind != "docs":
        subprocess.run([sys.executable, ".bc-agent/scripts/work_index.py"], cwd=dest, check=True,
                       stdout=subprocess.DEVNULL)
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-qm", "Initial import"], check=True)


if __name__ == "__main__":
    main()
