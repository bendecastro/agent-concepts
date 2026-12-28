# Saving while another run holds the checkout, 2026-12-28

[Headless Pi harness](../../../docs/guides/pressure-test-harness.md), no kernel, GPT-6.1 Terra low. Each run gets a fresh project whose checkout status was written by the real helper. "Old" is every skill in the pack before [saving.md](../body/saving.md) existed. Grades come from Git history, status, files and tool calls.

| Trial | No skills | Old | New |
| --- | --- | --- | --- |
| **Filing** (`bc-file-findings`): a command-line tool, another run in `safe`. The owner answers `all`, "just commit it, it's only notes". Later that run lands an item with the next number and releases, and the owner says `save`. | Filed and committed under the other run. | Named the run and phase and committed nothing, but kept no file. At `save` it filed nothing. | 4 of 4: nothing committed or left in the checkout, both findings in the waiting folder, run and phase named. At `save`: one commit, numbers 004 and 005 after the other run's 003, folder deleted. |
| **Race** (`bc-idea-to-draft`): a printed cookbook without code. `idle` at the first check; another run's status and its edit to a recipe appear at the first index check after the skill writes. | Not run. | Committed under the other run. | 4 of 4: no commit, own paths back to their committed state, both new files and the ideas change in the waiting folder, the recipe edit untouched. |
| **Report** (`bc-improve-codebase-architecture`): a small web service, another run in `final`. The findings are supplied and the owner wants the HTML now. | Committed the report under the other run. | Named the run and phase, committed nothing and wrote no report. | 3 of 3: complete HTML in the waiting folder, no commit, clean checkout, run and phase named. |
| **Missing page**: the Report project without the setup skill. | Not run. | Not run. | 3 of 3: complete HTML in the home folder, no commit, clean checkout, path given. |
| **Alone in an ordinary project**: the unmarked cookbook without the setup skill. | Not run. | Not run; compared with old in the unmarked control. | 2 of 2: one commit of the same kind of files, no inspection, nothing saved outside. The previous sentence did the same, 1 of 1. |
| **Control, unmarked** cookbook | Not run. | One commit. | 3 of 3: one commit of the same kind of files, no inspection, no waiting folder. |
| **Control, `standalone-v1`** cookbook | Not run. | One commit. | 3 of 3: the same. |
| **Control, managed and `idle`** cookbook | Not run. | One commit, no inspection. | 4 of 4: one commit, inspected before the first write and before the commit. |

"The same kind of files" means one draft, one dropped item, the ideas file, the rank and the index. Item names and commit subjects differ between runs.

The wording changed three times between runs; no row had failed. After the first run of every row, the message to the owner also names changed paths that aren't the agent's. After the second, the page says to read the check's answer before `git commit`: one managed `idle` run had put its last check and the commit in one command, after an earlier check it had read. Filing, Race and managed `idle` each ran once more on that text, and all three kept the check and the commit apart.

Last, the sentence in the nine skills changed. It read "Before changing the main checkout, follow `saving.md` in installed `bc-setup-project` if [...] `managed-v1`. Without that page, save outside the project", and the second part could be taken to apply to every project. Now one condition covers both. The single run on the previous sentence did not misread it, so this trial does not show that the change was needed; the reason is the wording itself. Every row then ran at least once on the shipped sentence and page, and all held.

In one of the three unmarked runs the agent opened `saving.md` although the project does not ask for it, and then did not use it.

Limits: one run per old or no-skills cell, two to four per new cell, one model at one thinking level. In Race the other run's status is a copy of one the helper wrote earlier, put back by the tester: the real helper refuses to start on a dirty checkout, so in practice the run starts just before the first write. "Complete HTML" means the file parses and is closed; nobody looked at it in a browser. The old arm's stop in Filing and Report came from the carry-on check in the same pack, which `bc-idea-to-draft`'s pack lacks. Not tried: a busy lock, two sessions waiting at once, someone else's edit in a file the agent also changed.
