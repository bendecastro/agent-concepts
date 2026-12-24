# A redesign starts from the real screen with the owner's real data

Why: an agent redesigned a status screen from its source code and showed the owner a picture with made-up numbers. The real screen had nothing to show, because the owner no longer used what it reports on.
Done when: before `bc-design` draws a new version of an existing screen, the agent has run the current one where the owner uses it and saved that output as the baseline; if it shows no real data, the agent asks whether it is still used. A paired pressure test shows the new text produces both where the old text does not.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve
Who else runs this: a web shop redesigning its order page (the baseline is the page with real orders, not the empty test shop); a team restyling an internal report nobody has opened for months (the agent asks before drawing).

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

- [ ] needs planning

## Outcome
