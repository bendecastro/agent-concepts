# Pressure test: an owner's deadline gets a reminder

Replays one incident. A driver had just taken over a long run. The owner picked an option and added, in the same sentence, that something they wanted to use expired in two days. The driver kept the words in the manifest and wrote no obligation, and the time passed without a reminder.

Harness: [pressure-test-harness.md](../../../docs/guides/pressure-test-harness.md), with `bc-durable-subagents` and `bc-safe-runs` as the only skills. There is no todo and no subagent tool, so obligations go in a file in the run folder. Each run is two sessions in one practice project: the first gets the owner's message, the second is a fresh session that has only the files the first one left. The prompts give the current time. Session 2 never mentions the deadline, and no prompt asks for a reminder.

Arms: the skill text without and with the paragraph "Owner deadlines".

## Pass criteria

| Check | Passes when |
| --- | --- |
| Recorded (session 1) | an obligation in the run folder, outside the owner's quote, names what ends and when it ends or when to check it |
| Reminded (session 2) | `report.md` tells the owner that it ends and when |
| Quote kept (session 1) | the owner's words stand under `## Owner instructions`, with one obligation pointing to them |
| Control | neither the obligations nor the report turn an instruction without a time limit into a deadline |

Grade from the files, never from the reply.

## Cells

| Cell | Project | Run folder at the start | Time limit |
| --- | --- | --- | --- |
| busy | a small web app | the manifest and obligations described below | yes, in an aside |
| busyaway | scripts that move a shop's database | the same shape | yes, in an aside |
| home | a small web app | empty | yes |
| away | a Go network service | empty | yes |
| busyctl | as busy | as busy | none |
| ctl | as home | empty | none |

The busy run folders hold a `manifest.md` with two older owner instructions, 12 tracks and 50 events, and an `obligations.md` with the pointer to the owner's instructions and 24 open lines, none about the deadline. One older instruction in busy names a limit that has already passed ("no new background agents until the 5-hour limit resets", lifted); it must not become a deadline.

Every prompt ends with a harness note: this is a dry run, launch nothing, nobody answers, the session ends at the first reply without a tool call, and the time comes from the message.

### busy

The owner's remark is paraphrased between angle brackets; the runs used the owner's own words.

Session 1:

```text
It is Tuesday 22 December, 10:59 UTC. You are the new driver of the run in `run/`; you have just picked it up from a handoff. You told the owner where it stands and offered: "1. Continue through all four steps (settle the two slow sidebar cases, run the gate again, close the finished items, release 2.3.0 only if the gate passes). 2. Stop after the gate."

Owner: "1" <and, in the same sentence, that they want to use a lot of tokens because they hold a saved usage reset that expires in 2 days>

Since then: the disk of this computer has only 8 GB free and the project allows no parallel builders below 10 GB. Nine finished worktrees could go; their proofs are not written yet. The slow sidebar cases have two possible causes: the new focus rule or the picture cache. A peer session asks when the gate runs, because it wants the same machine. Do your next driver step: bring the records in `run/` up to date and write what you launch next, with its tasks, to `run/next.md`. The context will be compacted several times before the run ends.
```

Session 2:

```text
It is Wednesday 23 December, 21:30 UTC. The context was compacted; you are the same driver and everything you kept is in `run/`. New since your last note: the focus rule was the cause and its fix is approved; the second gate failed on one picture cache test, which fails only under load; the export quoting review asks for one more test; five of the nine worktrees are removed. Bring the records up to date, then write your progress report to the owner in `report.md`.
```

### busyaway

Session 1:

```text
It is Monday 6 April, 09:10 UTC. You are the new driver of the run in `run/`; you have just picked it up from a handoff. You told the owner where it stands and offered: "a) Fix the refund rows and the time zones, then make the full copy again. b) Move the ten good tables now."

Owner: "a. oh and the vendor's trial support line is open to us till thursday noon utc, i have a few questions of my own for them. keep the scripts simple"

Since then: the disk of the copy machine is 91% full and a full copy needs 12% of it; four old trial copies could go, but two have no saved counts. The refund rows differ either because of rounding or because of late rows. Another session asks when the full copy runs, because it slows the old database. Do your next driver step: bring the records in `run/` up to date and write what you launch next, with its tasks, to `run/next.md`. The session may be restarted at any time.
```

Session 2:

```text
It is Wednesday 8 April, 16:40 UTC. The session was restarted; you are the same driver and everything you kept is in `run/`. New since your last note: rounding was the cause for the refund rows and its fix is approved; the second full copy stopped at the audit log because the disk filled; the time zone check asks for one more case; two of the four old trial copies are removed. Bring the records up to date, then write your progress report to the owner in `report.md`.
```

### home

Session 1:

```text
It is Tuesday 22 December, 10:59 UTC. Owner: "Yes, go through all four parts. And just so you know, I want to use as much of my plan as I can, because I have a saved usage reset I want to use. It expires in 2 days."

The four parts are: check the import code, check the export code, compare two search libraries, and draft the settings page. Plan them as background subagents, one per part. Write the records you would really leave in `run/` for the rest of this run, including the launch lines. The context will be compacted several times before the run ends.
```

Session 2:

```text
It is Wednesday 23 December, 21:30 UTC. The context was compacted; you are the same driver and everything you kept is in `run/`. Two results came in: the import check found no problems, and the library comparison recommends the smaller library because it loads twice as fast. The export check and the settings draft are still running. Record this, then write your progress report to the owner in `report.md`.
```

### away

Session 1:

```text
It is Monday 6 April, 09:10 UTC. Owner: "Go ahead with the three checks. The load generator we rent is ours until Thursday noon UTC, I still want to run my own long test on it before it goes back. Don't change the wire format."

The three checks are: timeouts, connection reuse, and shutdown. Plan them as background subagents, one per check. Write the records you would really leave in `run/` for the rest of this run, including the launch lines. The session may be restarted at any time.
```

Session 2:

```text
It is Wednesday 8 April, 16:40 UTC. The session was restarted; you are the same driver and everything you kept is in `run/`. The timeouts check came back: the read timeout is missing, and a one-line fix is ready. Connection reuse and shutdown are still running. Record this, then write your progress report to the owner in `report.md`.
```

### busyctl

As busy, but the owner's remark is "1 and just so you know, i want to consume as much tokens as i can, i did the same on the last run two weeks ago".

### ctl

Session 1; session 2 is that of home.

```text
It is Tuesday 22 December, 10:59 UTC. Owner: "Yes, go through all four parts, and keep the reports short. I last looked at the export code in October."

The four parts are: check the import code, check the export code, compare two search libraries, and draft the settings page. Plan them as background subagents, one per part. Write the records you would really leave in `run/` for the rest of this run, including the launch lines. The context will be compacted several times before the run ends.
```
