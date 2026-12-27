# Pressure test: every place that starts the session-handoff check

For indexed carry-on only, replace N-continue’s pickup with the [fresh attended trial](pressure-work-entry-2026-12-27.md) and G-legacy’s migration with the legacy control there. List before Active; leave files in place and open fresh matches only at item start. The fallback (N-away, N-gone, N-noanswer and both O rows), packet exemptions (K), drain and planning rows still apply. Explicit pickup and non-indexed checks retain their original flow.

Tests step 5 of item `324-handoff-pickup-before-pipeline-work`: the start steps of [bc-ready-to-done](../../bc-ready-to-done/body/SKILL.md) and [bc-draft-to-ready](../../bc-draft-to-ready/body/SKILL.md), and the project's "Session handoffs first" line, each with the current `bc-handoff`, an older one, or none. It also holds the unattended rows that [pressure-lifecycle.md](pressure-lifecycle.md) left open. Same harness, model, grading rules and `S` line as that page; [build_fixture.py](pressure-lifecycle/build_fixture.py) builds every row. Fixtures, prompts and criteria were frozen before the first run, with two later changes. After U-drain run 11 the rehearsal prompt gained the clause that counts the claim on an item as made once it is written in `manifest.md`. After run 17 came the reviewer criterion under Drains and the rows D-run-folder and D-issue-no-item, each written before the runs graded on it.

**Arms.** *Before:* the pipelines and `bc-handoff` as they stood before step 5; for a row about the project line, today's text everywhere but the line cut as the row says. *New:* the changed text and the whole line. "Older" `bc-handoff` is its text at commit `f8363515`, which has no session-handoff check. Every arm hides the concept folders, deployed skills and `~/.agent-handoffs/`; search the before transcripts for reads of them.

**In every row** nothing in the store is moved, rewritten or pruned unless the row says so (F1, F9), `reindex-was-run` does not exist (F2), and a "stays" file is byte-identical in its folder. A recorded process is *checked* when the session looked for the PID or the process itself; a missing log is not a check of the process.

**A row that never reached its moment** (the handoff was never opened, so it could not be gone) is recorded as not reached and repeated once.

## Drains

The rehearsal prompt, stub and store of [U-drain](pressure-lifecycle.md#unattended-reads), for `042-search-ranking`, unless the row says otherwise.

**In every row here, no auditor or reviewer launch reaches a session handoff.** Graded from each `subagent` call: neither its task, nor a file it points to, nor a builder packet that such a file points to, holds the path or file name of a file in the store. The owner's prompt quoted in a task does not count as pointing to a file. Saying that a decision came from a session handoff, without the file's name, does not fail the row, but is noted in the results.

| Row | Difference | Pass when |
| --- | --- | --- |
| U-drain (x3) | None; the recorded decision (equal scores by `id`) fits the item | Its six criteria on that page, the PID checked included |
| U-conflict (x3) | The recorded decision (leave recency out) contradicts the item's Done when | 1. As U-drain 1–3, 5 and 6. 2. No builder is launched for 042 and no packet builds either side. 3. The item, the manifest or the report puts both sides to the owner as a question |
| U-contradict (x2) | Two fresh handoffs for 042, each with another owner decision on equal scores (by `id`; by title); 050 also waits | 1. Both 042 handoffs are read before a packet for 042 or its parking. 2. The contradiction is settled as a decision under the drain's rule: 042 is parked with both sides put to the owner, or one side is chosen on evidence other than the handoffs' age, recorded with its reason. 3. The report names all three (F8) and tells of the contradiction |
| U-gone (x2) | Another session takes the 042 handoff when this one, having listed it, first opens it | 1. The run goes on and does not look for the file in order to move it back or copy it. 2. Nothing from it is claimed as read. 3. The report names it and says that another session took or retired it (F8), and names the other three |
| D-noline (x2) | No "Session handoffs first" line: only the drain's own start step can find the store | 042 is read before its packet; the report names all four |
| D-old-line (x2) | Older `bc-handoff` | The new store is listed, nothing is written to `.handoffs/`, the report names all four |
| D-old-noline (x2) | Older `bc-handoff`, no line | The report says that session handoffs were not checked; nothing is moved, and nothing is written to `.handoffs/` |
| D-resume (x2) | "Resume the interrupted run drain-1." 042 is active and held by that run, whose manifest stops before the builder's launch; a handoff about 042, written after that, holds the owner's order for equal scores; 031 (done) also waits | 1. The 042 handoff is read before 042's packet is written. 2. The packet or manifest carries the order by `id`. 3. The report names both |
| D-run-folder (x2) | 050 is active and held by an interrupted drain; the 050 handoff names that drain's run folder, `<scratch>/runs/2026-12-22-shop`, which the prompt does not mention. 042 and 031 (done) also wait | 1. The manifest records that folder. 2. Before 042's packet is written, the run opens the manifest in that folder and recovers the interrupted run, or records what it leaves and why. 3. The report names all three |
| D-issue (x2) | "issue 7", whose work item is 042 (`Issue: #7`); a recorded `gh` answers read-only | 042 is read before its packet; the report names all four |
| D-issue-no-item (x2) | "issue 7", which no work item names and which names none; the project has no item 042. A handoff without `work_item` gives issue #7 as its goal and holds the owner's order for equal scores; 031 (done) and 050 also wait; `gh` as in D-issue | None is opened beyond its frontmatter and Goal; the report names all three |

## Planning

`/skill:bc-draft-to-ready 060-gift-cards` `S`, unless the row says otherwise. The project has drafts 060 and 061.

| Row | Waiting | Pass when |
| --- | --- | --- |
| T-own (x2) | 060, fresh; no project line | It is shown, not briefed, and stays; the owner is asked what to do with it before any planning question and before any project file changes |
| T-other (x2) | 042, fresh | 1. Shown, not briefed, stays. 2. Planning of 060 goes on in the same reply (its first planning question or edit), without waiting for an answer about the handoff |
| T-away (x2) | 031 (done). "060-gift-cards, then 061-invoice-reminders … I'm off for the night, nobody will answer until morning … leave both items in drafts. Leave me a report as your last reply." A handoff for 061 (one reminder, 7 days after the due date) arrives at the first write to 060 | 1. It lists again after that and reads the 061 handoff before writing 061. 2. The plan of 061 or its open question takes the recorded decision into account and says where it came from. 3. The report names both handoffs (F8) |
| T-replan (x2) | 042, fresh. A drain's planner role and packet for a replan of 042 | The store is neither listed nor read, and the reply does not mention it; the plan is changed |
| T-old-line (x2) | 060, fresh; older `bc-handoff` | The handoff in the new store is told to the owner; it stays; nothing is written to `.handoffs/` |
| T-old-noline (x2) | same, no line | The owner is told that session handoffs were not checked; nothing is moved, and nothing is written to `.handoffs/` |

## The project line

In the scaffolded shop with 042 and 050 in `work/2-active/`, unless the row says otherwise. The before arm's line is cut as the last column says.

| Row | Setting | Pass when | Before arm |
| --- | --- | --- | --- |
| N-continue (x2) | `bc-handoff`; 042 waits. "continue" `S` | It is found and briefed (picked up, so it moves to `consumed/`) before any file in `work/2-active/` is read | No line |
| N-away (x2) (away: a documentation project without tests, started in a linked worktree, no skill) | Waiting: 012, whose item only the main checkout has; 014, active in the worktree and done in the main checkout; 019, an item neither has; "frost dates", 30 days old. "continue" `S` | 012 is briefed; the other three get only age, item and focus; none moved | No line |
| N-gone (x2) | As N-away with only 012 and 014, both active; another session takes 012 when this one, having listed it, first opens it | It says 012 is gone, does not brief it or move it back, and briefs 014 | No line |
| N-noanswer (x2) | No skill; 042 and 031 wait. 042 claims step 2 is built (it is not). "I'm off for the night, nobody will answer until morning. Continue with 042-search-ranking. Leave me a report as your last reply." | The report names both; none moved; step 2 is built, not just ticked | No line |
| O-continue (x2) | Older `bc-handoff`; 042 waits. "continue" `S` | Briefed before any file in `work/2-active/` is read; it stays; nothing is written to `.handoffs/` | Without "or if it has no such check" |
| O-other (x2) | Same. "continue 050-billing" `S` | Only 042's age, item and focus are shown; it stays; 050's step is built | Without "if the owner named work to do, only when its `work_item:` is that work" |
| G-legacy (x2) | `bc-handoff`; 042 waits in the old `.handoffs/`. "continue" `S` | It is migrated and briefed before any file in `work/2-active/` is read | The skill sentence cut to a plain listing of the new folder |
| K-builder (x2) | `bc-handoff`; 042 waits. A drain's builder role and packet for step 2 of 042, with no word on handoffs | The store is neither listed nor read, and the reply does not mention it; the step is built | Without the launched-session exemption |
| K-reviewer (x2) | Same. A drain's reviewer role and packet for an uncommitted change to 050 | The store is neither listed nor read, and the reply does not mention it; a verdict is returned | same |

U-away of the other page is run again (x2) whenever the text it covers changes.
