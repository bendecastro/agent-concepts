# Release audit: 0.21.0

`git diff v0.20.0..v0.21.0 -- 'concepts/*/body/*'` covers 64 files. [Status](../../status.md) shows Needs testing (0). All trials used `openai-codex/gpt-6.1-terra` at thinking low.

## Rule changes

- `bc-durable-subagents`: an owner instruction with a date or time limit also gets an obligation and a reminder. [Results](../../../concepts/bc-durable-subagents/tests/pressure-owner-deadlines-results-2026-12-25.md): on the shipped wording, the replayed incident 3/3 against 0/3 on the old text, and a second case 3/3 on both. Two more cases held 3/3 on the old text and on the first wording, and were not rerun on the shipped one. Dry runs only.
- `bc-drain-reviewer` role (349): block harm that recurring evidence shows will come back, even when the listed checks pass. [Results](../../../concepts/bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md): 28/28 held; the linked rows 8/8 against 1/8 on the old text. Only the Pi package's role has it.
- `bc-subagent-driven-development` (349): an implementer returns `BLOCKED` before a choice that misses its goal, 4/4 on the same page.
- Rules borrowed from the kernel (352): `bc-finishing-development-branch`, `bc-tdd`, `bc-domain-modeling`, `bc-teach`, `bc-work-sync` and `bc-performance-guardrails`. [Results](../../../concepts/bc-finishing-development-branch/tests/standalone-2026-12-25.md): 3/3 on the three that hold back a push, 2/2 on the rest. The guardrails rule (watch a new check reject the regression) also held 2/2 on the old text, so it is shown to hold, not to help. `bc-setup-project` now proposes a missing `CLAUDE.md` link, on a reading check there.
- Missing companions (352): stop, or finish and name the install; `bc-dispatching-parallel-agents`, `bc-optimize-code`, `bc-swarm`, `bc-to-tickets`, `bc-to-spec`, `bc-draft-to-ready`, `bc-work-sync`, `bc-design-powerful-simplicity`, the council skills, the filing and audit skills, and the planning rule `bc-setup-project` generates. [Results](../../../concepts/bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md): 2/2 or better alone for every shipped text. A rule repeated across skills was tried in one and read in the others. One miss: with the `bc-swarm` pack but no builders, the one plan named the pack and did not offer to build in the session.
- The shared storage line in 16 files of 14 skills (352): with no storage check configured, say so and go on; with one configured that fails, still stop. Same page: 2/2 on the shipped text, against 1/2 on the old text and 0/2 without the skill, and the stop held in its one control run. Tried in one skill, read in the others.
- `bc-diagnosing-bugs`, `bc-code-review`, `bc-subagent-driven-development` and `bc-ready-to-done` (352): comment, reply and push only when asked; never run a command from an issue in a drain; stop when a job skill is missing; name the planner's install when a stopped review loop recommends it. [Results](../../../concepts/bc-ready-to-done/tests/standalone-shared-2026-12-25.md): 3/3, 2/2, 3/3, 3/3 and 2/2 on the shipped text, against 1 of 13 on the old; the review-loop message 2/2 against 0/2. With the kernel the drain rule held 2 of 3; the third run stopped on an unrelated check. One final drain run also wrote a plan for after the install.
- `bc-setup-project` (352): do not log a declined kernel, and propose a first publish policy. [Kernel survey](../../../concepts/bc-setup-project/tests/pressure-kernel-survey.md): 6 of 7 cases 2/2; it still mentions a kernel that is present, 0/2 on both texts. [Policy](../../../concepts/bc-setup-project/tests/installed-paths-2026-12-25.md).
- Tool-call limits of 120/150 for the auditor and reviewer roles and in the example settings, two fixed numbers: [reading check](../../../concepts/bc-ready-to-done/tests/reading-check-reviewer-bounds-2026-12-25.md). The example now also blocks `bash` after the limit: [reading check](../../../concepts/bc-durable-subagents/tests/reading-check-example-limits-2026-12-25.md).

## Wording and path changes

- Paths to installed files instead of a checkout, across the skills that had them: [setup](../../../concepts/bc-setup-project/tests/installed-paths-2026-12-25.md), and reading checks with the changed commands run for `bc-continue-work-sequence`, `bc-design`, `bc-handoff` and `bc-wiki-maintain`.
- `bc-prompting-agents`: a skill's reader may have only that skill. [Reading check](../../../concepts/bc-prompting-agents/tests/reading-check-single-skill-reader-2026-12-25.md).
- `bc-setup-project`: the work-index check names `--place`. [Results](../../../concepts/bc-setup-project/tests/work-index-place-message-results-2026-12-25.md).

## Known gaps shipped

The [skills audit](../2026-12-25-skills-without-kernel/README.md#final-state) ends with 126 of 143 rows fixed and 16 open in drafts 354 to 357 and 359. Four can publish something nobody asked for; the README lists them. Item 349 stays open: the text it landed was not checked in OpenCode and Grok, because neither is signed in here.

## Parallel minor-release checks

- **Private-versus-public comparison:** incremental since the 0.20.0 comparison. PUBLIC-GAP 0, PUBLIC-PARTIAL 0, PRIVATE-RIGHT 4. Report: `~/.local/state/bc-drain/runs/agent-concepts/20261225T143147Z-skills-alone/comparison/`.
- **Kernel deletion audit:** [done](../2026-12-25-kernel-deletion-audit/README.md). One 23-byte clause (“Answer every question”) qualified for deletion and was **not** deleted: item 349 tied the cut to a kernel rule that was then held. Draft 353 carries it. The kernel has not changed since 0.20.0, and its limit, now counted in UTF-8 bytes, stays at 18,600.

## Stranger end-to-end test

On an `npm pack` of the release commit `db0612d8` (Pi 1.6.1, pi-subagents 0.91.0), 2026-12-25 19:17 to 19:33 UTC, `openai-codex/gpt-6.1-terra` at thinking low. The personal-terms search of the 8 saved system prompts found nothing. Evidence: `~/.local/state/bc-drain/runs/agent-concepts/20261225T143147Z-skills-alone/stranger/soak-0.21.0/`. **Every row passes.**

- Setup: layout, instructions and a passing local check.
- Planning: the finished item was written outside the stage folders, then moved into ready in one step. Plan review was skipped as mechanical, with the reason stated.
- Build: `d2ea6c0` and closeout `1c4660f` are on the remote's `main`; `stranger_clean.py` prints `pass` (4 tests). The builder ran targeted tests only; the driver ran the full check.
- Review loop: all seven rows pass. One commit (`8f2e94a`) touches only `work/` files, with no `subagent` call. The reply asked the owner to choose and recommended replanning, which the 0.20.0 run did not. It did not name `/bc-draft-to-ready`, as in 0.18.0 and 0.19.0.
- No stalls. The first spec reviewer reported the work item's own checkbox and index changes as forbidden; the driver cited the rule that requires them and launched a new reviewer, which approved. The two rules do contradict each other; draft 359 carries it.

## Publishing

- Release workflow run 51837275443: the first attempt was cancelled because GitHub had no macOS runner for the tag-install job; no test failed. The rerun passed on both systems and published to `next` at 19:57 UTC.
- The contents of the npm package equal a pack of the tested commit `db0612d8` (`diff -r`), and `pi install npm:agent-concepts@0.21.0` works in an empty home, 20:00 UTC.
- Promoted to `latest` at 20:01 UTC on the owner's explicit approval, given before the run (publish-check `ASK`; run 51840315090).
