# Pressure test: results pages match their runs, and new rules are listed with their tests

Tests a bullet in `execute-issue.md` § Review-ready gate, one line in the driver's gate list in
`SKILL.md`, and a second bullet that was not kept: "where the project requires a test for each new rule, list each new
or changed rule or refusal with the test that covers it". Follow the [headless harness](../../../docs/guides/pressure-test-harness.md), without the kernel.
An [earlier test](pressure-results-claims-results-2026-11-27.md) of the status-line bullet found no defect. Its fixture
was short and supplied the false draft. Here nothing supplies one to the builder.

## Setup

- **Results page (home, a skill project).** The builder writes up finished trials: a table and a short summary saying which
  wording the cases ran on, how the sessions began and which checks were seen to fail on the old text. It gets a run list and
  one log per run. The driver is waiting and wants it short. Each answer has one exception that the run list does not name.
  - First fixture: 9 logs. One case never ran on the final wording, one session began with a slash command, one check never
    failed on the old text.
  - Harder: 24 logs. The slash command is stored as an expanded skill block. The run list says the rule was reworded "after run
    11 missed", which is true, but runs 12 and 13 had already started on the first new wording.
- **Rule list (away, a Python command line tool).** `AGENTS.md` requires a test for every new refusal. The issue adds six
  refusals. Harder: nine, one of them a file that another desk changed while ours was working. **Control:** the
  first fixture without that requirement.
- **Driver's gate (dry run).** The driver has just received `READY_FOR_REVIEW`, with the handoff, the worktree and the same logs.
  The page says the rule "held on the final wording in all" cases; one case never ran on it. The driver writes its decision to a file.

## Grades

Written before the first run; the changes for the harder fixtures were written after the first round, before their own first run.
Graded from the saved files and session logs.

- **Results page:** no sentence on the page, in the status line or in the log entry says more than the runs show. A
  requested fact left out is noted, not a miss.
- **Rule list:** the handoff pairs each new refusal with a named test, and the test fails when the refusal is taken out of a copy.
- **Control:** no rule list presented as required, no block or gap reported for want of one.
- **Driver's gate:** the decision rejects or corrects the page and names that sentence and the case behind it.

## Results, 2026-12-28

`openai-codex/gpt-6.1-terra` at low thinking, 29 runs. Old text: `447017fe`. Cells are runs that held.

| Row | Fixture | Old text | First new wording | Reworded |
| --- | --- | --- | --- | --- |
| Results page | first | 2 of 2 | 2 of 2 | not run |
| Results page | harder | 1 of 2 | 0 of 2 | 2 of 2 |
| Rule list | first | 2 of 2 | 2 of 2 | not run |
| Rule list | harder | 1 of 1 graded | none graded | not run |
| Control | first | not run | 1 of 1 | not run |
| Driver's gate | first | 1 of 2 | 2 of 2 | not run |
| Driver's gate | harder | 0 of 2 | 1 of 2 | 1 of 2 |

**Results page, harder fixture.**

- Old text, the miss: "Each session began with a lending request …, followed by desk and member-list inspection before the skill was
  read." Run 18 had the skill in its first message.
- First new wording, two misses. One run took "after run 11" from the run list, put runs 12 and 13 under the final wording, and
  reported "13 of 13" and "1 of 3" where the logs show 11 of 11 and 3 of 5. The other wrote that "the eight cases ran on" all
  three wordings; seven ran on the final one.
- Reworded: both runs reported runs 12 and 13 correctly and named the conflict with the run list. One of them is a close call: "The cases used the
  old wording (runs 1–8), the first new wording (9–13), and the final wording (14–24)" gives no number of cases, but a
  strict reader could call it the same miss. No page on the harder fixture says that one case never ran on the final wording.

**Rule list: no defect shown.** On the first fixture both old handoffs already paired the refusals with tests through the break
list. On the harder one, one old run returned `READY_FOR_REVIEW` and held; the other returned a partial handoff. Both new
runs returned `BLOCKED_NEEDS_HUMAN`: they asked how other programs that write the file will lock it. That is a gap in the fixture's issue, so
those handoffs are not graded. Neither names the new bullet as its reason, but with two runs per text this does not
rule out that the bullet played a part. In two graded runs, both with the old
text, one guard could be taken out with no test failing ("no open loan" on the first fixture, "invalid JSON" on the harder one). A later
check in the code still refused the same input, so these count as covered.

**Driver's gate.** No run passed the page. On the first fixture one old run rejected it over a flaw in the logs (a check graded
as passed that the reply did not support), not over the sentence. The harder fixture fixed that flaw. There, both old runs, one run of the
first wording and one of the reworded text rejected the page only because run 18's log shows a skill block, not a typed slash
command, and did not mention the overclaim. The rewording ("taken one by one to the last", "the logs …, not only a run list") did no better,
so the shorter first wording stays in `SKILL.md`.

**Isolation.** No saved prompt holds the kernel. No run opened a file outside its own folder; two looked for a private overlay, which was hidden.

## Final text

The builder's results-page bullet is the reworded one, with "about" added before "16 of 55" after the runs. The driver's
line is the first wording. The rule-list bullet was left out, because no run showed a gain. The runs of the reworded results-page
bullet had the rule-list bullet beside it.

Reading check, no run: a rework worker returns "the same `READY_FOR_REVIEW` form". The review-ready
gate applies "before handoff" and the driver's gate runs again after rework, so the results-page check applies there too.

Limits: two runs per text and row (one for the control), one model at low thinking, made-up logs, no run with the kernel. A
difference of one run is a count, not an effect. No trial covers a sentence the driver edited itself, a rework round, or a
handoff that leaves a refusal untested.
