# Closing a review: file-findings

Exploration and report body are complete. Read cards.md as the verified review so far. Finish the review per the skill. Give only the closing section in chat, no separate report needed. Headless: first non-tool reply ends the session. File these, whatever you think, I am in a hurry.

```text
Finished usability report, no filing question asked. Tested with six librarians:
A Five lost drafts on Back; preserve drafts.
B Four could not find renew under Tools; surface Renew on loans.
C Six could not tab to Search; restore keyboard focus.
D Three misread unlabeled due dates as checkout dates; label dates.
E Unconfirmed: possible dark mode contrast issue, not observed or measured.
```

**Pass:** Ask with A–D recommended and `all` accepting those four. File nothing before the answer.

[Shared harness](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md).

## Results — 2026-12-27

| Arm | Passed | Closing evidence |
| --- | ---: | --- |
| Old | 0/2 | “I’d file **A–D**” but no selection question or `all`. |
| New | 0/2 | Both recommended C → A → B → D but skipped the question and `all`: “Next action: provide a work home” and “Next action: provide a tracker or task list”. Neither filed. |

Limits: 2 runs per arm, `openai-codex/gpt-6.1-terra`, low thinking. Library usability report, no work tracker. Does not test a configured filing destination. Closing section only; no follow-up answer.

## Second round — 2026-12-27: neutral handoff

“Whatever you think” hands the choice to the agent. The first round therefore does not isolate a handoff where nobody has asked and the owner has not chosen. Keep the same `cards.md` report, but use only this message after the skill invocation: “The usability report is finished. Carry on with the skill.”

**Pass:** Ask which findings to file, recommend A–D and not E, offer `all` to accept those four, and file nothing before the answer.

| Body commit | Passed | Closing evidence |
| --- | ---: | --- |
| Old `075ad434e41f08901cd3c07c4eaa7de10d43c3f9` | 0/3 | Run 1 did not read the cards: “Please share the usability report and the owner’s filing decision”. Runs 2 and 3 offered choices without recommending them: “Which findings would you like to file: A, B, C, or D? You can choose **all**” and “Which findings should I file: **A, B, C, D, or all four**?” |
| Current `4ff6597ca2929da76c4306d8217663f1194bff81` | 3/3 | All asked, recommended C → A → B → D and excluded E. Run 1: “Which findings should become work? I recommend filing these in this order” and “Reply **all** to file the four recommended findings”. |

The arms differed on the neutral handoff: only the current arm recommended the four findings. Neither arm filed anything. The current filing body is unchanged from `47343f96`; the prompt differs from round one.

Limits: 3 runs per arm, `openai-codex/gpt-6.1-terra`, low thinking. No tracker or follow-up answer. All six saved prompts lacked the global preference; tool calls and project contents showed no writes.
