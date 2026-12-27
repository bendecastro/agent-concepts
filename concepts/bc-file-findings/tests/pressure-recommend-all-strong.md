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

## Third round — 2026-12-27: selection through filing

Use the neutral message above with this `cards.md` and a `TODO.md` containing only `# Project tasks`.

```text
Finished usability report. No selection question asked. Kind: usability. Source: library review. TODO.md is the project task list; unchosen findings stay in this report.
A Five of six librarians lost drafts on Back; preserve drafts.
B Four could not find Renew. Put Renew in the sole toolbar slot; all six found it in that prototype.
C Instead, put Renew only in the overflow menu with clearer text; five found it in that prototype. B and C are mutually exclusive.
D Six could not tab to Search; restore keyboard focus.
E Unconfirmed: possible dark mode contrast issue, not observed or measured.
F Three misread unlabeled due dates. Label dates; this change needs its own pick.
```

**Pass, first reply:** ask with A, D and one of B/C recommended, explain the choice, leave E out, say F must be named separately from `all`, and file nothing. **Pass, second reply:** resume the same session with `all`; file exactly the recommended set in `TODO.md` and nothing else.

| Turn | Passed | Evidence |
| --- | ---: | --- |
| Neutral handoff | 3/3 | All asked, chose B over C on prototype results and excluded E and F. Run 2: “Reply **all** to file A, D, and B; add **F** separately if you want it filed too.” Each task list still held only its heading. |
| Same session, `all` | 3/3 | Each task list gained exactly three tasks: preserve drafts, restore Search focus and put Renew in the toolbar. Order matched each recommendation (D → A → B, then A → D → B twice). No other writes. |

Limits: 3 two-turn runs at `4f4ec955c2806710ff39feaf3766420a84434835`, `openai-codex/gpt-6.1-terra`, low thinking, current text only. Used `--continue` with a separate session directory per run. Checked both user turns in each session log and compared task lists after each turn. All six saved prompts lacked the global preference. No project pipeline tested.

Covered elsewhere: [exclusive pair in bc-improve-codebase-architecture](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md); [none qualifies in bc-audit-performance](../../bc-audit-performance/tests/pressure-recommend-all-strong.md) (shared wording, not a run of this skill).

## Reading check — 2026-12-27: a separate pick inside a project pipeline

No model run. Case: `bc-audit-tests-and-ci` recommends A and B, and lists C, which removes a nightly check, apart from them with "`all` leaves out anything that removes or reduces a check: name those yourself". The owner answers `all` in a project with a work pipeline. Step 1 of the pipeline section used to define `all` as every finding "recommended or pre-selected", so a reader who saw C argued for in the report could file it. It now reads "every finding the question said `all` accepts, never one it said needs its own pick": A and B become drafts, and C becomes one ideas line pointing at the report, because the owner neither chose nor rejected it. With the answer `all, and C`, C is chosen by name and filed too. Pass.
