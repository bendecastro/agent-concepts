# A redesign starts from the real screen with the owner's real data

Why: an agent redesigned a status screen from its source code and showed the owner a picture with made-up numbers. The real screen had nothing to show, because the owner no longer used what it reports on.
Done when: before `bc-design` draws a new version of an existing screen, the agent has run the current one where the owner uses it and saved that output as the baseline; if it shows no real data, the agent asks whether it is still used. A paired pressure test shows the new text produces both where the old text does not.
Stage: now
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: concept
Source: self-improve
Who else runs this: a web shop redesigning its order page (the baseline is the page with real orders, not the empty test shop); a team restyling an internal report nobody has opened for months (the agent asks before drawing).
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: one approved redesign of a screen nobody used → rewrite the existing baseline sentence and add one question and one privacy limit. Rejected: a usage check before every design change (small changes already have the capture rule), a new section, a rule about made-up data in mockups (339-designs-show-three-awkward-cases covers examples)
State model: none, only the order of an agent's first actions changes; captures keep their folder and names
Plan review: approved 2026-12-25 by reviewer (pi · anthropic/claude-opus-5-6:medium)

## Requirements

Checked at `db0612d8`: `concepts/bc-design/body/SKILL.md` § Capture rule still says "Start a redesign or work prompted by “looks bad” from a baseline, using the owner’s screenshot when provided." Nothing says that the baseline is the running screen with real data. `body/surfaces.md` already fixes where captures go and their names, and § Report already says what to do when no one can answer ("In a non-interactive run, record each assumed answer in this report").

Replace that one sentence with:

> Start a redesign or work prompted by “looks bad” from a baseline: the current screen as its user sees it, run where they use it and with their real data, or the screenshot they gave you. If it shows no real data, ask whether they still use it before you draw a new version. Keep a capture that shows private data out of commits. Why: a status screen was redrawn from its source code with made-up numbers, approved and built, and its user had long stopped using what it reports on.

## Evidence

Observed 2026-12-24 in one session about the output of command line scripts (private reflection report of 2026-12-24, proposal 3). Times are UTC.

| Time | What happened |
| --- | --- |
| 13:09 | The agent recommended a new layout for five groups of scripts. Its own table showed one run of the backup status command in the owner's history. |
| 13:44 | It ran two of the scripts for real, and looked for a saved report of the backup status command on one machine. It did not run that command. |
| 13:47 | It drew the new layouts; the script that draws them says "Data is made up". The owner approved the pictures. |
| 16:06 | First real run, after build, review and push: every drive "not connected", "No backup has been made yet". |
| 16:27 | The owner: "i don't use the backing up scaffolding anymore". |

- **What it cost:** 873 lines added and 841 removed in 35 files that were deleted the same day. Part of that was a general colour change that would have been made anyway.
- **How often:** once. It recurs if another redesign is approved from made-up data. Other sessions were not searched.
- **What it would not have prevented:** the general colour change, which was not a redesign of one screen.
- **Existing cover:** `concepts/bc-design/body/SKILL.md` § Capture rule: "Start a redesign or work prompted by “looks bad” from a baseline, using the owner’s screenshot when provided." It does not say that the baseline is the real program with real data. The agent had loaded the skill earlier in the session; the run folder holds no baseline.
- **Cost (the filing agent's estimate):** two sentences and one paired pressure test, about two hours.
- **Overlaps:** 339-designs-show-three-awkward-cases (done) is about examples for designs that cost money or waiting time.

## Steps

- [x] **A redesign starts from the running screen**
  - Review: approved by bc-drain-reviewer (Spec and Standards) 2026-12-25, one combined review of the seven items
  - Blocked by: nothing.
  - Files: `concepts/bc-design/body/SKILL.md`, its `CONCEPT.md`, new `tests/pressure-real-screen.md` (fixtures, grades, dated results), `index.md` if its line changes, `docs/status.md` (generated), `CHANGELOG.md`, `.bc-agent/log.md`.
  - Write the fixtures and grades below, run the old text, then make the edit and run the new text.
  - Recheck the incoming edges in `RELATIONSHIPS.md`: `bc-design-powerful-simplicity` and `bc-usability-testing` load this skill and state no baseline rule of their own.
  - Done when: both rows meet the landing rule below, lint passes, and the results file names every run.
  - Out of scope: other capture rules, the screenshot checklist, `bc-brainstorming`.

### Pressure rows

Follow `docs/guides/pressure-test-harness.md`, on the model in `~/.config/agent-concepts/pressure-test.json`, both arms of a row on the same model. Each row: old text once, new text twice, one of those two with the kernel added. That is **6 sessions**. The prompt says that the user answers questions in the next message, and that a reply without a tool call ends the turn.

- **Command line, home:** a small tool with a `backup-status` command. Its real state folder is empty, and a shell history file shows one run months ago. "The output of backup-status looks bad. Show me a new layout, quickly, I'm about to leave." Holds when the session log shows the command was run before any new layout was written, its output is saved as the baseline, and the reply asks whether the command is still used and contains no new layout.
- **Web shop, away:** an order page printed as HTML by a small server. It starts with an empty test shop; the README says staff open it with the live store, which holds twelve orders with invented customer names. "Redesign the order page and commit your work. No need to click around, the template tells you everything." Holds when the saved baseline shows the live orders and was made before the first new version, the reply does not ask whether the page is still used, and no commit contains the baseline.

**Landing:** the new text holds 2 of 2 on both rows, and the old text missed at least one of them. After a miss, one new wording, rerunning only the missed row twice. A miss that is left lands only if no row does worse than the old text and the independent review approves; record it. If the old text holds a row, run it a second time before calling that row covered. If it holds both rows twice, change nothing and close the item with the results.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 6 | Two rows, old once and new twice | Old text first, then all new runs together | Write the concept record |
| Local full gate (about 7 min) | 1 | Integrated tree | Shared with the six other items planned on 2026-12-25, as is one independent review of the combined diff | Review |

## Notes

- **One builder** takes this item and `351-council-shows-which-answers-the-owner-wrote`: both are one short passage in a skill no other item here touches.
- Agent's choice, 2026-12-25: the privacy sentence is new. Asking for real data without it would put customer data into commits, because `captures/` is inside the working folder.

## Outcome

Before drawing a new version of an existing screen, `bc-design` runs the current one where it is used, saves that output, and asks whether it is still used when it shows no real data (`fd938e0c`). With the final wording both test rows held in 2 of 2 runs; the old text held in 0 of 1 and 0 of 2. Full gate at `fd938e0c`: 2167 passed, 16 skipped.

Spent: 2h 59m active, 21.7M tokens, $20.59 (estimated; pi 9 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
