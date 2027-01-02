# Recommend every strong finding, not just one

Why: a review that finds several separate things worth doing recommends only one, so the owner has to ask for the rest. On 2026-12-27 a council architecture review rated 11 of 12 findings Strong, recommended one and asked which to explore; the owner answered that all 12 would be done. The same question on 2026-12-12 was also answered with all of them (10).
Done when: for everyone who installs the skills, a review whose findings can all be done recommends every strong one, in order, and one answer accepts them all. One pick remains only where findings rule each other out.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Who else runs this: a small command-line tool reviewed by one person gets the same list in a chat reply, with no report file or work folders; a team's web service with an issue tracker gets it at the end of the report, and `all` files only the recommended ones there.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6:medium
Weight: the owner had to ask for the rest twice → one sentence where a recommendation is written, no new tool or check
State model: none, wording only
Plan review: none: each step is easy to undo and is tested old against new, then reviewed, before it lands
Build driver: pi · anthropic/claude-opus-5-6:medium
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-sonnet-5-6:medium
Rounds: 2 blocking reviews, 0 replans

## Requirements

From the owner, 2026-12-27: recommend all the strong ones by default; change every skill that recommends just one; it must reach everyone; go ahead now rather than later.

Agent decisions, 2026-12-27:

- **Skills only; the kernel stays as it is.** Each skill carries its own sentence, because people install skills without the kernel. A kernel sentence was written and tested on 2026-12-27, then dropped: the old kernel already recommended every fix in six of six runs and no row improved. With the unchanged kernel loaded, the new architecture review text passed three of three.
- **Skills without a Strong rating** recommend every finding whose evidence supports acting on it. In `bc-self-improve` a one-off normally stays unmarked, so single incidents do not become rules.
- **The test audit's `all` leaves out anything that removes or reduces a check.** The owner picks those by name after reading what stops being caught; the skill already required that.
- **Findings that rule each other out get one pick. With nothing worth doing, recommend nothing.**

## Where the habit is

Found on 2026-12-27 by searching all public skill bodies for the wording; not every body was read in full.

| Place | Today |
| --- | --- |
| `concepts/agent-kernel/body/AGENT-KERNEL.md`, questions to the user | "mark one option recommended" |
| `concepts/bc-improve-codebase-architecture/body/SKILL.md`, sections 2 and 3 | "a top recommendation", "Which of these would you like to explore?", "When the owner picks one" |
| `concepts/bc-council-improve-architecture/body/SKILL.md` | takes its ending from the skill above |
| `concepts/bc-audit-performance/body/SKILL.md`, section 3 | "top recommendation" and the same question; `bc-council-audit-performance` takes its ending from here |
| `concepts/bc-audit-tests-and-ci/body/SKILL.md`, section 3 | the same |
| `concepts/bc-self-improve/body/SKILL.md`, Output | "Mark one item recommended" |
| `concepts/bc-file-findings/body/SKILL.md` | no default for callers that reach filing without asking, such as `bc-usability-testing` |
| `docs/guides/workflows.md` | quotes the old question three times |

Already right: `bc-find-bugs` and `bc-council-audit-security` pre-select every confirmed finding, and `all` accepts them.

## Steps

- [x] **Five skills recommend every strong finding** — Blocked by: nothing. Files: `body/SKILL.md`, `CONCEPT.md` and `tests/pressure-recommend-all-strong.md` of `bc-improve-codebase-architecture`, `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-self-improve` and `bc-file-findings`; `docs/guides/workflows.md`. Branch `recommend-all-strong`. Done when old and new text have run on the same prompts, the new text meets the criteria written before the runs, and an independent review approves. One accepted exception: with nothing to recommend, `bc-self-improve` said so in three of three runs but left out the closing question the criterion asked for; the re-reviewer agreed that no question is needed there. Out of scope: skills that already pre-select every confirmed finding.
- [x] **Try the same rule in the kernel** — Blocked by: nothing. Tested old against new and not adopted; result in `concepts/agent-kernel/tests/pressure-recommend-all.md`.
- [x] **Land it and drop the private copy** — Blocked by: both steps above. Done when the full gate passes on the integrated tree, the changelog, index and log name the change, it is pushed as the publish policy allows, the installed copies of the five skills hold the new text, and the private preference line is gone. Out of scope: the release, which is the owner's.
  Review: approved by round-3-reviewer anthropic/claude-sonnet-5-6 at 075ad434..efe44c61 2026-12-27
  Gate: pass scripts/gate at 3d33af91 2026-12-27

## Notes

The trials ran on `openai-codex/gpt-6.1-terra` and were run by `openai-codex/gpt-6.3-astra`. Reviews: `anthropic/claude-opus-5-6` and `openai-codex/gpt-6.3-astra` asked for changes, then `anthropic/claude-sonnet-5-6` approved.

## Outcome

Landed 2026-12-27. The architecture, performance, test and self-improve reviews recommend everything worth doing, in order, and `all` accepts it; filing findings follows the same rule. In the test audit, `all` never takes a change that removes or reduces a check. The two council versions close the same way through the skills they run. The kernel stays as it was: a sentence for it changed nothing in trials. Others get this with the next release.
