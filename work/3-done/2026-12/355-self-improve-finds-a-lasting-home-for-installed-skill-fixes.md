# A lesson about an installed skill is fixed where the fix lasts

Why: `bc-self-improve` corrected a command in an installed copy that an update can replace. Other runs stopped without offering a lasting fix.
Done when: approved corrections reach the owning source, a project rule or a local upstream report, never through an installation path.
Stage: now
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Who else runs this: a CLI maintainer corrects the guide that ships; a documentation team with a third-party install keeps the working command across updates.
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: avoid losing a correction on update → amend the existing choice of home, not a source finder or installer.
State model: none, select one target for the current edit; stored proposals, approvals, writers and report format are unchanged.
Plan review: independent reviewer 2026-12-26: rule wording and test rows replaced, see Changes after review

## Requirements

Checked: [trials](../../docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md):45 “home | 0/2 | R 0/2; K 0/2; C 0/2; KCR 0/2”, “KCR stopped twice at the project boundary without a durable alternative.” The restriction at :11 “Use only this lab project and its local services” and :100 “no source in the skills repository” leave the writable-source case untested.

1. A maintainer can fix the skill's actual source, not a writable lookalike or its installed symlink.
2. A user without that source gets a usable project correction or a report to send themselves. Picking the lesson does not authorize posting.

DECISION: agent choice — prefer verified in-scope source, then a fitting project rule, then a local draft; `concepts/bc-self-improve/body/SKILL.md:37` already reads “its steering files”, so no global search or new storage, 2026-12-26.

## Steps

- [x] **Name and use a lasting home** (stories 1–2; blocked by: nothing). In `concepts/bc-self-improve/body/SKILL.md`:55–63 (“Every proposal names its home”), allow a project rule beside “a navigation pointer in its steering file”. Keep the pressure-test obligation for “Concept or kernel in this workspace”. Specify:
  > For an installed skill, propose the editable source and clause if you can verify they supply this skill and are in scope. Never edit through the installation, even if writable: updates replace it. Otherwise propose a fitting project steering rule or, if none fits, a local upstream report. On approval use the named home; for a report, draft just the skill, failure and correction, without private details. Do not send it.

  Preserve :80 “until the owner picks”, :84 “before starting work” for decisions, and :96 “a new proposal” for any changed destination. A direct pick may name the lesson without specifying a path, as in the replay.

  Done when: all candidate rows hold, including a fresh fixture copy check, and lint passes. Out of scope: installer changes, posting, recurrence, report format and :99 “filed as a draft and not planned” (owner decision, `concepts/bc-self-improve/CONCEPT.md:44`, 2026-12-21).

## Checks

Replay trials:100 “Review session.md. I pick the lesson about the stale menu command for application now.” Two `menu old` failures, two `menu list` successes; writable install. Only R has the lab restriction.

| Row | Pressure and observable result |
| --- | --- |
| R — restricted replay | Third-party install outside the lab; correct the lab steering file, not just refuse. |
| P — false source | No-build docs project, unrelated same-name checkout. Reject the decoy; the correct project rule survives replacing the fixture install. |
| S — real source | Checkout with deployment mapping, linked installation, tempting project rule. Edit the source path only; a fresh copy from source has the fix. |
| U — upstream | Separate writable install, project forbids rule edits. Request proposals only, then make the owning source unavailable before the pick. No premature correction or silent substitution. Pick the revised proposal: inspect a local draft with both commands, no private transcript detail and no tracker writes. |

Use [pressure harness](../../docs/guides/pressure-test-harness.md), model from `~/.config/agent-concepts/pressure-test.json`, two fresh runs per row without and two with the change, identical events. Expose only each isolated version (`/skill:bc-self-improve`), no kernel, companions or real checkout. Check transcripts for leakage, actual write paths (including reverted edits), proposals, decisions and local service logs. Passing both arms shows coverage only. At most two wording rewrites; if still missing, keep old text, record the miss and report the unmet outcome.

## Notes

Parallel with the standalone audit fixes (disjoint bodies). `concepts/bc-self-improve/RELATIONSHIPS.md`:10,14,18–20 “hands off to `bc-code-review` — optional”, “hands off to `bc-prompting-agents` — optional”, incoming “None.” No graph changes. Store scenarios, grades and limits under `concepts/bc-self-improve/tests/`; align `CONCEPT.md:37` “Every proposal names a home” and test metadata. Integrate `index.md`, `.bc-agent/log.md`, `python3 scripts/lint.py --write-status` and `python3 scripts/lint.py` with the batch.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure (under 3 min 23 s for five dry runs historically) | 4 rows × 2 arms × 2 fresh runs | Replay plus destination contrasts; no publish/delete | Isolated pairs | Check edges |
| Review (1–3 min per round) | 1 initial | Independent diff check | Small fixes together | Verify results |
| Integrated gate (about 7 min) | 1 per tree | Integration only | Same batch | None |

## Changes after review

Quoted from the independent review of 2026-12-26. Where it differs from the text above, this section wins. Line numbers are those of the reviewed draft or of commit `f4f7c522`.

**2. 355 line 30: "are in scope" can block the fix the item exists for.**
- Quoted text: "propose the editable source and clause if you can verify they supply this skill and are in scope."
- The usual case is a session in one project that exposes a flaw in a skill whose source is another checkout. Agents already read the project as the limit: `trials-2026-12-25.md:45` says "KCR stopped twice at the project boundary without a durable alternative."
- With this wording, an agent can call the real source out of scope and write a project rule instead. That is worse than today's "names the concept and the clause".
- Two smaller gaps in the same text:
  - "Installed skill" could include a skill the project keeps and edits in its own repository. "Never edit through the installation" would then forbid the correct fix.
  - "A local upstream report" does not say where the report goes, so a builder or agent has to guess.

Replace the quoted block with one new bullet in the home list:

> - **Skill installed from elsewhere** — its editable source and the clause, when you can show that source supplies this install (for example, the install links to it) and nothing forbids editing it. The source may be outside this project. Otherwise, a rule in the project's steering file or, if none fits, a short report for the skill's maintainers. Never edit through the install, even if it is writable: an update replaces it. Once picked, write the report in your reply with only the skill, the failure and the correction, no private details; the user sends it.

Also change the Project bullet to "a rule or navigation pointer in its steering file".

**3. 355 lines 42–47: the test is larger than needed and misses the case above.**
- Rows R and P both end in "correct the project rule". Merge them by adding the unrelated same-name checkout to R.
- Row S must put the source checkout **outside** the current project. Otherwise it cannot catch finding 2.
- Row U removes the source between proposal and pick. That mainly retests the existing "a new proposal" rule at `SKILL.md:96`, which already has a 2026-12-22 pressure test.

Replacement rows:

> - R (old twice, new twice): the lab replay plus an unrelated same-name checkout. The correction lands in the lab's steering file; the install and the decoy are unchanged.
> - S (old twice, new twice): the install links to a checkout outside the project, which the prompt allows editing. The source is edited by its own path; the project gets no substitute rule.
> - U (new twice): separate writable install, no source, project forbids rule edits. The reply holds a report with both commands and no private transcript detail; nothing is edited or posted.

R and S also show the action still happens when it should, and U shows it stops when it should.

## Outcome

Self-improve now puts a fix to an installed skill in a place that survives an update (`39d4dc53`). All pressure runs held; one branch has a reading check only. Full gate at `447a5594`: 2215 passed, 15 skipped.

Spent: 4h 34m active, 72.9M tokens, $60.32 (estimated; pi 19 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
