# Where skills do not reach the agents that should use them (2026-12-21)

Three read-only scouts looked at one question from three sides: which skills fail to reach the agent that should use them, and why. Nothing was changed by the investigation. The work it led to is [item 322](../../../work/1-ready/322-skills-reach-the-agents-that-need-them/plan.md).

| Report | Question | Method |
| --- | --- | --- |
| [evidence/launch-paths.md](evidence/launch-paths.md) | What does each subagent role get when it is launched? | role files, harness settings, the pi-subagents docs |
| [evidence/repo-gaps.md](evidence/repo-gaps.md) | Where does this repository itself leave a skill unreachable? | `concepts/relationships.json`, `concepts/public-skills.json`, every concept body, lint |
| [evidence/measured-use.md](evidence/measured-use.md) | Which skill files were actually opened? | 14 days of Pi session logs: 4,101 session files, 1,349 parent sessions and 2,752 child runs; scripts `evidence/scan.py` and `evidence/an.py` |
| [evidence/wording-and-model.md](evidence/wording-and-model.md) | Does wording, model or task fit decide whether a child opens its skill? | the same logs, re-scanned with model, role prompt and task text per run (`evidence/scan2.py`, `an2.py`–`an5.py`) |

The reports are captured evidence and describe one owner's machine, including private role names and settings. They are kept unedited.

## The main finding

Handing a skill to a child does not put its text in front of the child. pi-subagents gives a child each listed skill's name, description and file location; the child opens the file only if it decides the task matches. Measured over the 14 days:

| Role | Runs with the skill listed | Result |
| --- | --- | --- |
| reviewer | 180 | the review skill was opened in 60, not opened in 120 |
| worker | 222 | `bc-tdd` not opened in 105; `bc-minimal-solution-ladder` not opened in 122 |
| pipeline builder (`bc-drain-worker`) | 436 runs, skills arrive as task text | 49% opened any skill they were handed |
| re-reviewer | 41 | all 41 opened a handed skill |

So a skill reaches an agent only when three things hold: the agent can find the file, something tells it to open the file at the right moment, and the file it opens holds the rule. The reports found gaps at each of the three.

## Limits

- 14 days, Pi logs only. Other harnesses were not scanned.
- 1,219 of the 2,752 child runs have no identifiable role; pressure-test sandboxes among them inflate some counts.
- A read through a search tool is not counted. Opening a skill does not show it was followed.
- The parent session did not re-run the scan scripts.
- The follow-up report explains most of the reviewer and re-reviewer difference by model, with wording mattering for the model that opens least; it could not fully separate the two.
