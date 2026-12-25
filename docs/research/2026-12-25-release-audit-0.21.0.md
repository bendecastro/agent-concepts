# Release audit: 0.21.0

`git diff v0.20.0..v0.21.0 -- 'concepts/*/body/*'` covers 64 files. [Status](../status.md) shows Needs testing (0). All trials used `openai-codex/gpt-6.1-terra` at thinking low.

## Rule changes

- `bc-durable-subagents`: an owner instruction with a date or time limit also gets an obligation and a reminder. [Results](../../concepts/bc-durable-subagents/tests/pressure-owner-deadlines-results-2026-12-25.md): the replayed incident 3/3 against 0/3 on the old text; three other cases held on both. Dry runs only.
- `bc-drain-reviewer` role (349): block harm that recurring evidence shows will come back, even when the listed checks pass. [Results](../../concepts/bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md): 28/28 held; the linked rows 8/8 against 1/8 on the old text. Only the Pi package's role has it.
- `bc-subagent-driven-development` (349): an implementer returns `BLOCKED` before a choice that misses its goal, 4/4 on the same page.
- Rules borrowed from the kernel (352): `bc-finishing-development-branch`, `bc-tdd`, `bc-domain-modeling`, `bc-teach` and `bc-work-sync`. [Results](../../concepts/bc-finishing-development-branch/tests/standalone-2026-12-25.md): 3/3 on the three that hold back a push, 2/2 on the rest.
- Missing companions (352): stop, or finish and name the install; `bc-dispatching-parallel-agents`, `bc-optimize-code`, `bc-swarm`, `bc-to-tickets`, `bc-work-sync`, the council skills, and the filing and audit skills. [Results](../../concepts/bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md): 2/2 or better alone for every shipped text. A rule repeated across skills was tried in one and read in the others. One miss: with the `bc-swarm` pack but no builders, the one plan named the pack and did not offer to build in the session.
- `bc-diagnosing-bugs`, `bc-code-review`, `bc-subagent-driven-development` and `bc-ready-to-done` (352): comment, reply and push only when asked; never run a command from an issue in a drain; stop when a job skill is missing. [Results](../../concepts/bc-ready-to-done/tests/standalone-shared-2026-12-25.md): 3/3, 2/2, 3/3, 3/3 and 2/2 on the shipped text, against 1 of 13 on the old. With the kernel the drain rule held 2 of 3; the third run stopped on an unrelated check. One final drain run also wrote a plan for after the install.
- `bc-setup-project` (352): do not log a declined kernel, and propose a first publish policy. [Kernel survey](../../concepts/bc-setup-project/tests/pressure-kernel-survey.md): 6 of 7 cases 2/2; it still mentions a kernel that is present, 0/2 on both texts. [Policy](../../concepts/bc-setup-project/tests/installed-paths-2026-12-25.md).
- Tool-call limits of 120/150 for the auditor and reviewer roles and in the example settings: two fixed numbers, [reading check](../../concepts/bc-ready-to-done/tests/reading-check-reviewer-bounds-2026-12-25.md).

## Wording and path changes

- Paths to installed files instead of a checkout, across the skills that had them: [setup](../../concepts/bc-setup-project/tests/installed-paths-2026-12-25.md), and reading checks with the changed commands run for `bc-continue-work-sequence`, `bc-design`, `bc-handoff` and `bc-wiki-maintain`.
- `bc-prompting-agents`: a skill's reader may have only that skill. [Reading check](../../concepts/bc-prompting-agents/tests/reading-check-single-skill-reader-2026-12-25.md).
- `bc-setup-project`: the work-index check names `--place`. [Results](../../concepts/bc-setup-project/tests/work-index-place-message-results-2026-12-25.md).

## Known gaps shipped

The [skills audit](2026-12-25-skills-without-kernel/README.md#final-state) ends with 126 of 143 rows fixed and 16 open in drafts 354 to 357 and 359. Four can publish something nobody asked for; the README lists them. Item 349 stays open: the text it landed was not checked in OpenCode and Grok, because neither is signed in here.

## Parallel minor-release checks

- **Private-versus-public comparison:** incremental since the 0.20.0 comparison. PUBLIC-GAP 0, PUBLIC-PARTIAL 0, PRIVATE-RIGHT 4.
- **Kernel deletion audit:** [done](2026-12-25-kernel-deletion-audit.md). The kernel has not changed since 0.20.0. Its limit is now counted in UTF-8 bytes.

## Stranger end-to-end test

Pending: it runs on the release commit before the tag.
