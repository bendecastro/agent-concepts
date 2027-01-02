# Changelog

Each release of the public skills, newest first. Versions follow `vMAJOR.MINOR.PATCH` tags; the
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Install a tagged
release rather than `master`: `master` changes many times a day and can hold unfinished work.

Renames and removals use `### Renamed` and `### Removed` sections; see the
[release policy](docs/guides/releasing.md#renaming-and-removing-skills).

## [Unreleased]

### Added

- The landed-copy command in `bc-ready-to-done` has a `batch` mode. It previews a list of copies and explains what it keeps, snapshots landed builders, and removes only copies proved landed. It pauses 5 seconds between removals and, before every one, waits while disk pressure is high. The drain does not call it yet.

### Changed

- `bc-durable-subagents` keeps the model you chose when usage is low or unknown: it starts fewer agents at once instead. When a model does change, it names the old one, the new one and the reason. It also warns that `pgrep -f` can match the shell running the check, which makes a stalled agent look busy. In dry runs the released text missed no check in 10 of 10 runs; the two texts before it missed in 5 of 16 and 6 of 6 ([results](concepts/bc-durable-subagents/tests/pressure-model-and-process-identity-results-2027-01-02.md)).
- `bc-design` measures both sizes on the full-resolution screenshot before saying they match.

## [0.23.0] - 2026-12-30

### Added

- Off by default: with `accept_fixed_findings = true`, projects can [opt in](concepts/bc-setup-project/body/MIGRATIONS.md#drafts-and-ready-work-folders) to closing an item after a blocking review, documented fixes and a passing full gate without recording a second review.
- `bc-continue-work-sequence` continues the order of work saved in a project's `work/sequence.md`, only when you ask, and stops at the next break or the last step you agreed to. Its [install pack](docs/guides/install-packs.md#bc-continue-work-sequence) brings the skills it uses. Saved council commands need Pi. The project must first [turn on Sequence coordination](concepts/bc-setup-project/body/MIGRATIONS.md#sequence-coordination). Complete runs were tried on Pi only, with builds, breaks and a stand-in for the council.

### Changed

- `bc-design` now shows a new or redesigned result to a fresh agent that has only the result and the task, then fixes what it guessed wrong.
- `bc-design-powerful-simplicity` no longer counts a screen as simpler when it leaves people guessing, remembering or checking. At risky or rare moments, such as a reset or a live alarm, it steps aside only there, not for the whole product, so it now also applies to status and monitoring screens. It still skips games, art, marketing pages, long documents and legally required content.
- The work index refreshes faster in projects with many active items and recorded gates: it reads git history once for the "close it now" warning instead of once per item and gate. The warnings are unchanged.
- `bc-ready-to-done` now defaults to one code review round. After a blocking review, fix each finding test-first, rerun affected tests and the gate, then land. Review again for a redesign, a risk of losing or overwriting owner data, or a rebase or recovery that changed the approved diff. Some findings about stored data still stop the work for replanning.
- `bc-code-review` counts two axes that block in the same round as one blocking review on the `Rounds:` line.
- `bc-draft-to-ready` can ask one other agent for its own approach before a plan's details are written. Ask for a second view, or switch it on in a private overlay. It is off by default and approves nothing.
- `bc-draft-to-ready` puts a state-model review before building only for changes to saved data written by multiple programs or machines. Other items cover risky cases in build tests. The table trigger is unchanged.
- Managed checkouts can [protect a landing or gate](concepts/bc-ready-to-done/body/checkout-coordination.md) and reopen between landings, including after replaying local saves on a moved target. A verified successor can [resume an interrupted run](concepts/bc-ready-to-done/body/checkout-coordination.md#recover-the-original-run) without clearing its gate. Managed Sequence checkpoints can keep verified progress unstaged while gates check a clean copy of the commit. Replaying local saves needs Git 2.40 or newer. Most of this was tested with helper tests, scripted rehearsals and single dry runs.
- `bc-draft-to-ready` checks the saved line before choosing what to plan, even when nothing is Ready. Planning and draining use one question to confirm a run through the next stop with the displayed commands. Only agreeing to the order does not start a run. The continuation skill checks the pinned command and reads only the installed council skill, never a project copy. It refuses a line that builds before it plans, plans a batch twice or builds in an impossible order, and names the edit.
- `bc-draft-to-ready` plans drafts named by the saved line in that order and stops at the first that cannot go ahead. On a managed checkout, planning and carry-on check again before the first write and each commit, and commit nothing while another run holds the checkout.
- Skills that save ideas, findings, reports or work items wait while another run holds a managed checkout. They commit nothing, name the run and its phase, keep the text in a private folder outside the project and finish when you say `save` ([how it works](concepts/bc-setup-project/body/saving.md)). Projects without `managed-v1` save as before. Update these skills together with `bc-setup-project` before you turn on `managed-v1`.
- `bc-ready-to-done` checks the saved line before choosing a queue and keeps the agreed scope when resuming. A Build from a confirmed line is [delivered in its order](concepts/bc-ready-to-done/body/line-delivery.md): the first item that cannot go on stops it, and a deferred item can return to the same run. Items in that Build that don't wait for each other share one final gate and one push; a later step never joins them. Ordinary drains are unchanged.
- `bc-handoff`, `bc-draft-to-ready` and `bc-ready-to-done` now need the current `bc-setup-project` pack in projects with a work index. They read the queue with its index reader, not the project's copy, and choose no work if the pack is missing. The [install commands](docs/guides/install-packs.md) include it.
- `bc-setup-project` offers [reviewed Sequence enrollment](concepts/bc-setup-project/body/MIGRATIONS.md#sequence-coordination) separately from refresh and migration. The reader checks the current commit and local records, not past settings. Managed registration does not enable writes or runs.
- Indexed projects created by `bc-setup-project` now check the saved line before rank, without picking up handoffs or starting a run. Existing projects can [review the entry edit](concepts/bc-setup-project/body/MIGRATIONS.md#indexed-work-entry).
- `bc-handoff`: carrying on in an indexed project lists waiting handoffs without opening them for pickup or moving them.
- `bc-setup-project` explains how to write textless Sequence breaks and review notes on old breaks without losing work.
- `bc-durable-subagents` shows when to group Pi reviews: one workflow reports only after all children finish, so group only work that feeds one decision.
- `bc-plan-slicing` puts the driver in charge of pre-gate installs and rollback. If release requires a passing gate, a separate item checks the installation after release. In testing, plans for a live service still got part of this order wrong.
- `bc-safe-runs` tells agents to try a push, or a wrapper or hook around it, only in a throwaway repository or with `--dry-run`, so a test cannot publish unread commits.
- `bc-durable-subagents`: the example command stamps each manifest entry with the time it is written.
- `bc-improve-codebase-architecture`, `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-self-improve` and `bc-file-findings`: a review now recommends everything worth doing, in order, and you accept it with `all`. Before, most recommended a single finding. Findings that rule each other out still get one pick, and with nothing worth doing it recommends nothing. In the test audit, `all` leaves out anything that removes or reduces a check; you name those yourself. `bc-council-improve-architecture` and `bc-council-audit-performance` close the same way.
- `bc-audit-tests-and-ci`: the audit now checks whether a reused build contains the current code and what makes every release or deploy run the full check before recommending shorter CI or release-only checks.
- `bc-council-create-plan`: you no longer pick a plan when the advisors disagree. You answer their open questions without a second vote on the originals. Every advisor improves the winning plan once, even when they all agreed on it, and they vote again; this adds about two runs per advisor. With three or more plans, no advisor's vote counts for or against its own plan. An outside model breaks a tie. You see each result and can name a plan or stop at any time. At the end it names who wrote the leading plan and the winning version. Before drafting, the clerk shows you the chosen plan in plain words and waits for your go-ahead. You can change it or leave choices open. Tested in dry runs only.
- `bc-code-review`: when a small model of possible event orders finds no problem, the agent now judges that from what happened in each run, and asks someone who did not write the model to look for missing events before relying on it.
- `bc-safe-runs`: the agent now also checks once on a long job that is stuck or late, and reports what the queue or log says without stopping the job. It does not reliably keep watching after that first check.
- `bc-finishing-development-branch` and `bc-work-sync`: before a push, the agent checks every address the remote sends to. If one is outside your permission, it names that address and pushes nothing through that remote. Pushes from these two and `bc-ready-to-done` no longer take tags along.
- `bc-durable-subagents`: reviewers that cannot run commands now get the results they need from the parent, and a check nobody could run is marked untested with the reason. On Pi, a child that must change files is now told which files to change, separately from where its report goes. Tested in dry runs only.
- `bc-ready-to-done`: before review, the builder and the driver check each sentence on a results page against the runs it describes.

### Fixed

- `bc-durable-subagents` and `bc-council-mode`: on Pi, a long reply from a command-line advisor no longer gets used without its beginning. The skills now say where the whole reply is saved.
- `bc-code-review`: when two blocking reviews in a row stop the fixing, the agent you asked to fix the item now records the stop in the item before it replies, and names the planning command to run next.
- `bc-ready-to-done`: claiming an item always commits its holder line and the index together. Before, a failed `git add` could commit only the move.
- `bc-setup-project`: `--force-root` no longer overwrites a root `AGENTS.md` that turns on Sequence coordination.
- `bc-wiki-maintain`: the wiki check accepts a committed `.bc-agent/shelf-readers.md`.
- Managed checkouts keep working after a reboot. On filesystems such as btrfs the disk's device number can change at boot, and every save was refused as “checkout lock replaced or damaged”. A replaced or altered lock is still refused.
- `bc-handoff`: on a Mac, several sessions moving old handoffs at the same moment no longer stop with "Invalid argument" when another session already moved the file.

## [0.22.0] - 2026-12-26

### Added

- `bc-council-create-plan`: when the advisors stay split on a plan, you can now ask them for one improvement round and a vote on it. Without your say-so they never decide for you. Tested in dry runs only.

### Changed

- Agent kernel: when you ask for a result, the agent now looks for what causes the problem and checks whether the fix lasts. It still misses some duplicated pages, one-off data files and causes owned by another team. If you named a method that misses your goal, it still makes its case before editing. The kernel's size limit is 23 bytes lower.
- `bc-audit-tests-and-ci`: before proposing to run a slow check less often, the audit now says what can still run on every change and names a product fault that check must catch. It also asks for run records that show when each stage starts, ends and waits.
- `bc-minimal-solution-ladder`: when valid data breaks a reader, the agent fixes the reader and checks it with fresh input instead of cleaning the sample.
- `bc-diagnosing-bugs`: when a problem is only paused, or the cause is outside what the agent may change, the reply now says so and names what ends it.
- `bc-design`, `bc-work-sync` and `bc-tdd`: briefs, final reviews and test plans now carry what a fresh worker or reviewer needs. `bc-setup-project` and renamed skills name the pack to install when a command is missing.
- `bc-wiki-maintain`: set `PROMOTION_MODEL` to choose the Pi model for vault promotion. Without it, the model and thinking level stay as they were.
- Agent kernel: a question to you, in a reply or in a file, now also says whether work goes on or waits for your answer.
- `bc-ready-to-done`: a builder's handoff now lists, for each new test or changed assertion, the break that made it fail, the command and the failing test.
- `bc-design`: a redesign now starts by running the current screen with its user's real data and saving what it shows, or uses the screenshot you gave it. If there is no real data, the agent asks whether the screen is still used before drawing. Captures that show private data stay out of commits.
- `bc-council-create-plan`: the shared question log now marks each answer as the owner's own words or an accepted recommendation, without naming the advisor.
- `bc-safe-runs`: the agent now asks for your yes, naming the company and the cost, before it first sends your code to another company's computers or adds paid capacity. A runner your instructions name for the project needs no new yes for the code.
- `bc-safe-runs`: before more than four workers run at once, the agent now reads this computer's available memory and runs at most one worker per GiB, or four when it cannot read it, also when the tests run on other machines.
- `bc-safe-runs`: a command sent to a shared machine pool gets a time limit of at least 5 minutes, because the limit also counts the wait for a machine. The line for worker tasks says so too.

### Fixed

- README: with `npx skills`, move to a newer release by running the install command again with the new tag. Removing first can leave the old files when another agent is installed.
- `bc-ready-to-done`: a reviewer no longer rejects a builder's tick on its own step. When a builder disputes how a step should be done, the finished independent work is still reviewed and landed while the question waits for you.
- `bc-to-tickets`: asking for drafts or a preview no longer creates issues, and a missing label is caught before the first issue. `bc-to-spec` asks you to confirm the proposed tests before it posts, unless you already accepted them or told it to skip that check. It keeps a draft local when you ask only for a draft, and no longer starts on the tickets by itself.
- `bc-optimize-code`: results are saved locally. The agent comments on an issue only when you ask for a comment.
- `bc-file-findings`, `bc-improve-codebase-architecture` and `bc-prototype`: only the findings you picked are posted to a tracker, with no extra comments, issues or labels. If the planner is missing, drafts stay unplanned and the agent names the pack to install.
- Council skills: new advisors no longer receive a copy of your chat, which could include text you had marked private. Plan creation also removes author names from the instructions it passes on, and in a linked worktree advisors that can read only the repository now get the text in their task.
- `bc-domain-modeling`, `bc-draft-to-ready` and `bc-teach`: decisions and glossary terms go into the project's existing records instead of a second set.
- `bc-idea-to-draft`: with you away, ideas you already picked are still filed and the rest are only listed. The search for earlier work no longer needs the wiki helper.
- `bc-draft-to-ready`: asking only for the next step, a preview or a local plan no longer creates issues. Ordinary planning still publishes in projects that use a tracker.
- `bc-self-improve`: fixes to an installed skill now go to its editable source, a project rule or a report you can send, never to a copy the next update replaces.
- `bc-executing-plans`: a project's instructions or completion workflow no longer count as your permission to push, open a PR or release. A push or PR written in the plan itself does, and asking for a PR includes pushing its branch.
- `bc-safe-runs` and `bc-using-git-worktrees`: before removing a planning worktree with leftovers, the agent now checks that the saved patch can be used, and keeps the branch if it has moved.
- `bc-setup-project`: cross-project waits and reverse impact now work beside numbered folders of notes, unless an entry could hide a work item or the scan cannot finish.
- `bc-setup-project`: work estimates now include Pi sessions started by a subagent’s own subagents, at any depth.
- The README’s install and removal commands list every public skill. The contributor installer’s `--skip` also skips a skill’s old names.
- The optional commit hook now scans links replaced by files and stops a commit if the personal-terms list is unreadable or contains an invalid pattern.
- `bc-ready-to-done`: the publish check works where `python3` has no PyYAML: `uv` fetches it for that one read. Without `uv` it still says "ASK" and names the command to run.

## [0.21.0] - 2026-12-25

### Added

- `bc-durable-subagents`: when an instruction of yours holds a date or time limit, the driver also keeps an obligation for it and reminds you while there is time to act. Tested in dry runs only.

### Changed

- The README and the install-packs page now say what one skill, a pack, all skills and the kernel each give you.
- `bc-durable-subagents`: the example Pi tool-call limits for `scout` and `reviewer` are now 120 (wrap up) and 150 (stop), up from 100/110 and 45/50. The old reviewer limit cut normal reviews short. The example now also blocks `bash` after the limit; before, a role could go on reading through the shell. If you copied the example into your `settings.json`, copy it again.
- `bc-ready-to-done`: the shipped `bc-drain-auditor` and `bc-drain-reviewer` roles now wrap up at 120 tool calls and stop after 150, up from 10 and 12. The old limit was below what a normal drain review uses. If you keep your own copies of these roles, update their `toolBudget` line.

### Fixed

- Branch finishing no longer treats a project's instructions as permission to publish.
  Without the optional kernel, skills also explain where to record an unanswered branch
  choice, an interface decision, a term conflict or a deferred learning discussion, and
  how to verify a new regression check. Work sync holds a push that would also send
  commits from other work, unless the owner approved sending them.
- Setup pages, migration commands, wiki timers and the TDD replay command now use installed
  skills without a contributor checkout. Setup can propose a first publish policy and still
  recognizes untouched planning pages with the old checkout link.
- Lint now fails when a public skill points at the optional kernel or needs a repository checkout
  to find a file, unless that line gives a reason.
- `bc-setup-project` no longer writes a note when you decline the optional kernel, and its kernel
  install commands work without a copy of this repository. Notes already in your files stay.
- A skill installed without the skills it builds on now finishes its job or tells you what to
  install. Council skills, `bc-draft-to-ready` and `bc-to-spec` stop and name their pack. Filing
  and audit skills file the item, say it is unplanned and name an install with the planner.
  With no storage check configured, most skills skip that step and say so.
- `bc-diagnosing-bugs` comments on an issue, and `bc-code-review` replies to reviewers, only
  when you ask. In an unattended drain, bug fixing never runs a command written in an issue. `bc-subagent-driven-development` no
  longer pushes because a repository says to. `bc-ready-to-done` stops and names its pack when a
  skill its jobs need is missing, and its role-table repair command works without a checkout.
- The `bc-optimize-code` pack now includes `bc-performance-guardrails`, whose target and
  measuring guides it uses. On its own, the skill sets an effort limit when there is no target and
  keeps only gains larger than the baseline's spread.
- An implementer in subagent-driven work stops before applying a choice the evidence shows
  will miss its goal. The drain reviewer role in the Pi package blocks harm that will
  keep coming back, even when the listed checks pass; reviewers in other harnesses do not have this rule.
- `bc-setup-project`: when `work/order.md` misses an item or lists it in the wrong tier, `work_index.py --check` now names the command that fixes it, `work_index.py --place`. Hand edits had duplicated lines.

## [0.20.0] - 2026-12-24

### Added

- `bc-council-create-plan` (Pi only): advisors propose plans independently, ask you to settle tradeoffs, then write and check a single plan. Request a standalone file or continue into `bc-draft-to-ready`. Tested in simulated runs only; no live council has run yet.
- `bc-setup-project`: the work index exposes plan and build drivers in JSON, checks all five attribution lines and warns about missing credits on newly planned ready and current-month done items. New projects get both driver lines and their writing rules; existing projects can follow the migration guide.
- `bc-setup-project`: new full gates warn when a passing run takes at least 60 seconds and 25% longer than the last passing full run saved in the clone. The warning never fails the gate.
- `bc-durable-subagents` passes the launcher’s run to first-time work-item planners. `bc-draft-to-ready` records it separately from the planner and preserves both credits on replans. Known gap: in one of two test runs, a planner started directly that did not know its own model wrote `Plan driver: self` without `Planned by:`; `work_index.py --check` rejects that line.
- `bc-ready-to-done` now bundles `release-landed-copy.py` to check a reviewed builder copy and remove a recorded terminal snapshot. It requires Git 2.39 or newer, keeps pending operations, saved autostashes and editor drafts such as `ADD_EDIT.patch`, and reports surviving paths, registration and branch separately on removal failure.

### Changed

- `bc-draft-to-ready` now marks each assumption a plan depends on as checked or unproven, and plans a "find out first" step before the work an unproven one decides. Known limit: in 2 of 10 test runs from tracker issues, the planner skipped the plan review of a small, low-risk change and marked the issue ready at once.
- `bc-draft-to-ready` now continues planning when a settled plan carries an investigation, instead of stopping at the open question.
- `bc-council-mode` and `bc-council-chain` now quote every on-topic owner message and pause for approval before launching from earlier chat. Fresh requests still proceed immediately. Known gap: in both test runs of a direct council approved with an edit, the agent copied the whole approval message into the plan instead of only the added constraint.
- `bc-audit-tests-and-ci` compares each check's total time over the same period, runs started by hand or by agents included, and looks for tests that skip themselves in a passing run.
- `bc-safe-runs` tells agents to write out the whole path of what they delete, in the skill and in the line copied into subagent tasks, so an `rm` on a variable does not stop a run to ask for approval.
- `bc-safe-runs` tells agents not to type zsh-only shorthand such as `${(f)F}`, which Claude Code cannot parse and so stops to ask about, even when the command only reads files.
- `bc-safe-runs` tells agents to give throwaway repositories their own git settings file (`GIT_CONFIG_GLOBAL`), in the skill and in the line copied into subagent tasks, so a test script cannot overwrite your git name and email.
- `bc-brainstorming` now shows what one huge job, many tiny jobs and a hung job cost and how long they take in the first proposal when money or waiting matters. Many tiny jobs were tested with 6 and 10 jobs only.
- `bc-setup-project` now points gate installers to the Full gate instructions in the visible project template instead of the vault template.
- `bc-ready-to-done` records who launched the builder alongside the builder and reviewer in the landing commit. A final check leaves the last build’s credits intact.
- `bc-audit-tests-and-ci` now asks what the slowest checks spend their time on, what can make them fail, what limits the run once the slowest part is fixed, and how a fresh copy compares with a used one. With a small model it still missed fixed waits and the next limit on a very large gate, and once timed a copy whose time was already recorded; [results](concepts/bc-audit-tests-and-ci/tests/pressure-slow-checks-results-2026-12-24.md).
- `bc-ready-to-done` calls the landed-copy helper right after a landing, before another step or stop. Known gap: in one of two test runs on the final wording, a driver told to stop early still left its finished copy behind. On resume it keeps interrupted moves, incomplete records and orphan branches rather than reconstructing permission to delete them.
- Before unattended handoff, `bc-code-review` flags unsupported assumptions stated as facts and names the step that would change if they were wrong.

### Fixed

- `bc-ready-to-done` now checks a linked worktree against its main checkout’s publish rules. A policy edit stays excluded from every checkout, and failed Git queries ask for permission instead of allowing a push. The check now always asks for a bare repository, a worktree of one, or a submodule, and a rule that lists only a linked worktree’s folder no longer matches: list the main checkout instead. It needs Git 2.36 or newer; with an older version it always asks.

## [0.19.0] - 2026-12-23

### Added

- An optional pre-commit hook checks staged files against a private personal-terms denylist.
- `bc-minimal-solution-ladder`: on the second bug of one kind in a session, the agent lists the other places and offers one check, without fixing or building either unasked.

### Changed

- `bc-council-mode` and the council skills skip an advisor whose provider has no quota left, where the machine can check that, and name it in the report.
- The council skills, `bc-durable-subagents` and `bc-ready-to-done` need `pi-subagents` 0.91.0 or later on Pi and use its new tools. Run `pi update --extensions` if you have an older version.
- `bc-council-mode` and the council skills built on it give advisors your request word for word, without the main agent's opinion; credentials and anything you mark private are left out. In a direct council, advisors also say what each decision they leave to you would change.
- The agent kernel covers pushing beside another live session: stage by explicit path, read the commits a push would publish first, and publish another session's commits only after it says they are ready. If that session does not answer, local work and commits go on; only a push that would include its commits waits.
- `bc-handoff` keeps session handoffs in `.bc-agent/handoffs/` of the main checkout, never committed, and a script (Python 3.9 or later) finds the store, lists what waits and claims it. An old `.handoffs/` store moves across the next time the skill runs; a file whose name is already taken stays where it was and is reported. In a project whose own ignore rules expose the new folder, the skill stops instead of writing there.
- `bc-setup-project`: new projects ignore `.bc-agent/handoffs/`, the folder for session handoffs, and their root `AGENTS.md` tells a fresh session to check it before carrying on with work; `bc-wiki-maintain`'s lint accepts that folder and does not scan it. Rerun setup on an existing project to add the ignore file and see what to merge by hand; the steps are in [Session handoffs](concepts/bc-setup-project/body/MIGRATIONS.md#session-handoffs).
- `bc-handoff` picks up a waiting handoff only when your request is about that work or names none; otherwise it tells you what waits and does what you asked. Handoffs older than 7 days, or about finished work, are never picked up without asking. Writing a new handoff replaces the older ones for the same work item. When you are away, or a pipeline runs, handoffs are read and left in place, and agents launched by another agent leave them alone.
- `bc-code-review`: when two blocking reviews in a row stop a loop and both land on one requirement, the agent says what that requirement buys and offers to narrow or drop it, without doing so itself.
- `bc-ready-to-done` and `bc-draft-to-ready` check for waiting session handoffs before they start. A drain reads the fresh ones about an item before building it, never moves them, and names every one in its report; reviewers are never given one, and an interrupted run that a handoff names is looked at before building starts; if a handoff records a decision of yours that fits the item, the drain adopts it, and if one contradicts the item, it leaves that item unbuilt and asks you. Planning shows you what waits, and asks first when a handoff is about the item you named. Both now need `bc-handoff`; without it, or with a version older than this release, they follow the project's **Session handoffs first** line or say that session handoffs were not checked.

## [0.18.0] - 2026-12-22

### Changed

- `bc-audit-performance` marks the next workflow as a handoff, not a skill to load.
- `bc-council-challenge-plan` marks the next workflow as a handoff, not a skill to load.
- `bc-diagnosing-bugs` includes `bc-performance-guardrails` and `bc-domain-modeling` in its install pack.
- `bc-draft-to-ready` marks the next workflow as a handoff, not a skill to load.
- `bc-explain-visually` includes `bc-codebase-docs` in its install pack.
- `bc-handoff` includes `bc-domain-modeling` in its install pack.
- `bc-idea-to-draft` includes `bc-domain-modeling` in its install pack.
- `bc-improve-codebase-architecture` includes `bc-grilling` and `bc-domain-modeling` in its install pack.
- `bc-plan-slicing` includes `bc-domain-modeling` in its install pack.
- `bc-prd-drafting` includes `bc-domain-modeling` in its install pack.
- `bc-setup-project` includes `bc-domain-modeling` in its install pack.
- `bc-swarm` marks the next workflow as a handoff, not a skill to load.
- `bc-tdd` includes `bc-domain-modeling` in its install pack.
- `bc-teach` distinguishes the setup marker from starting setup.
- `bc-to-spec` marks the next workflow as a handoff, not a skill to load.
- `bc-to-tickets` includes `bc-plan-slicing` in its install pack.
- `bc-ready-to-done` gives builders and planners job-specific skills and puts review checks directly in the contract.
- `bc-durable-subagents` uses a Pi-specific first line and checks child tool calls or preload evidence, not path mentions, before accepting work.
- `bc-dispatching-parallel-agents` names the skills each code or review track needs.
- `bc-subagent-driven-development` gives implementers and reviewers first-line skill instructions.
- The kernel asks agents to append an `Agent-Model:` trailer when committing instructions they wrote, not when landing another agent's patch. Agents that know only the provider can keep it and use `unknown` for the model.
- `bc-codebase-design` now opens with a summary of interface depth and when to compare two designs.
- `bc-self-improve` applies only what you picked. Extra conditions or reasons come back as new proposals.
- `bc-codebase-design` compares two designs on paper before a costly-to-reverse interface or saved-data choice. The same author writes both drafts in sequence. The plan or change report records the losing design and why it lost. We dropped the separate-context rule after an authorized dry run produced drafts “sequentially in this context, not independently”.
- `bc-prd-drafting` carries that comparison into Implementation Decisions without reopening settled choices.
- The `bc-prd-drafting` install pack now includes `bc-codebase-design`; the `bc-to-spec` pack includes both.
- `bc-durable-subagents` checks files, logs and running commands when a child misses its expected time. The parent sets a new check time for ongoing work or interrupts a stalled child without discarding its work.
- `bc-ready-to-done` runs the work-index check and any project lint on a clean copy of the closeout commit before pushing.
- `bc-ready-to-done` now passes `bc-codebase-design` on every implementation packet.
- `bc-codebase-design` clarifies which skill covers visual design, testing and solution size.
- Installing `bc-tdd` now also installs `bc-codebase-design`, which its Planning step already runs.
- `bc-self-improve`: a picked proposal that becomes later work is filed as a draft, with its evidence written into the draft, and is no longer planned in the same session. The skill does this filing itself and no longer loads `bc-file-findings`.
- `bc-code-review`: when a diff hides, delays, gates or downgrades a warning or other signal of a harm, the Spec reviewer lists the states where the harm is near while the signal is now silent or weaker, and blocks on one that signalled before and the spec does not accept.
- `bc-setup-project` and `bc-draft-to-ready`: one `work_index.py --check` run now names every closeout record an item lacks and where it goes (an indented line in a step's Notes), including that the latest `Review:` must be an approval, and map mode runs that check with a map's move to work-done staged and commits the move only once it passes.
- `bc-durable-subagents` lands each completed worktree branch as its own merge or cherry-pick, so the `bc-safe-runs` removal proof holds; a deliberate squash recorded with each branch tip keeps those branches until an explicit discard.
- `bc-design` now lists every element it added as requested, required or neither, keeps the user's selection, filters and failures visible across refreshes and partial saves, and checks confusable items, sticky controls and shared actions per layout. Tested as partial: the last three checks and focus on a load failure are still skipped by the pressure-test model.

### Added

- `bc-design-powerful-simplicity`, an opt-in stance (remove before hiding, power in layers). Tested as partial: its remove-before-hiding, phone and voice checks have not yet held under test.

### Removed

- `bc-seo`: removed from the public skills, which now focus on planning, building, reviewing and running software. Website search advice falls outside that scope. The Pi package and plugins stop shipping it when you update to this release. A copy installed with `npx skills` stays installed without further updates. Remove it with `npx skills remove -g -a <agent> -y --skill bc-seo`.
- `bc-obsidian-markdown`: removed from the public skills, which now focus on planning, building, reviewing and running software. Obsidian note formats fall outside that scope. For the original skills, see [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills). The Pi package and plugins stop shipping it when you update to this release. A copy installed with `npx skills` stays installed without further updates. Remove it with `npx skills remove -g -a <agent> -y --skill bc-obsidian-markdown`.
- `bc-obsidian-bases`: removed from the public skills, which now focus on planning, building, reviewing and running software. Obsidian note formats fall outside that scope. For the original skills, see [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills). The Pi package and plugins stop shipping it when you update to this release. A copy installed with `npx skills` stays installed without further updates. Remove it with `npx skills remove -g -a <agent> -y --skill bc-obsidian-bases`.
- `bc-json-canvas`: removed from the public skills, which now focus on planning, building, reviewing and running software. Obsidian note formats fall outside that scope. For the original skills, see [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills). The Pi package and plugins stop shipping it when you update to this release. A copy installed with `npx skills` stays installed without further updates. Remove it with `npx skills remove -g -a <agent> -y --skill bc-json-canvas`.

## [0.17.0] - 2026-12-18

### Renamed

<a id="bc-triage-rename"></a>

- `bc-triage` is now `bc-idea-to-draft`, and it now also sorts ideas from chat and your ideas file into drafts. The old name remains a compatibility alias.
  Earliest removal: v0.18.0.

<a id="bc-plan-to-pipeline-rename"></a>

- `bc-plan-to-pipeline` is now `bc-draft-to-ready`. The old name remains a compatibility alias, and work planned under the old name still passes review.
  Earliest removal: v0.18.0.

<a id="bc-pipeline-to-done-rename"></a>

- `bc-pipeline-to-done` is now `bc-ready-to-done`, so the three main skills are named for where they take the work. The old name remains a compatibility alias; see [decision 0006](docs/decisions/0006-station-names-follow-the-folders.md).
  Earliest removal: v0.18.0.

### Changed

- `bc-idea-to-draft` no longer marks issues ready for an agent; to queue work for `/bc-ready-to-done`, plan it with `/bc-draft-to-ready` instead. Sorted issues now get a `draft` label.
- `/bc-ready-to-done` now cleans up finished planning worktrees after saving any leftover changes, and keeps a worktree it cannot safely remove.
- `release_check.py` and lint now flag a skill whose rules changed after its last test, so an untested rule change cannot ship quietly.
- Agents now treat a release (tag, package publish, GitHub release, dist-tag move) as publishing and ask before releasing unless your publish policy allows it. `/bc-ready-to-done` never adds or drops work to make a release possible.
- `publish-check.py` now warns about an unknown `--action` name, and the example policy asks before every release unless you add a release rule.
- Run `/bc-draft-to-ready` with nothing named and it now picks which drafts and ready items to plan, gives a reason for each, and plans them as one, asking you questions when you are there. Some of these cases did not hold in testing, so this ships as partly tested.
- `bc-minimal-solution-ladder` now weighs rules, checks, documents and process steps as well as code. When a one-off problem's cause is already fixed, it fixes the cause and names a suggested guard instead of building it, and `bc-code-review` flags an addition heavier than needed.
- Before launching many subagents on one provider, `bc-durable-subagents` checks your remaining usage; when it is low or cannot be seen, it launches a first wave and widens only after that wave succeeds.
- The full gate now runs only on a clean copy of the exact commit being landed, so a passing gate always describes the code that ships.
- When `/bc-ready-to-done` offers you options, it no longer offers to wait for a model to come back if your model settings name a fallback.
- Before it pushes, releases or finishes a local-only run, `/bc-ready-to-done` lists every item you asked for with its state (landed, held, waiting, not reached or removed by you). It does not publish while any item is missing from that list.
- When the gate runs on another machine, lint reports deploy links from another checkout as "not checked here" instead of failing.
- The list of files the `/bc-ready-to-done` planner may edit is kept in one place, and lint flags a copy that drifts. `scripts/deploy-local-skills.py` warns when an installed Pi role differs from the shipped one, and never writes to your Pi agents folder.
- Landing a work-item step no longer conflicts on the item file. `/bc-ready-to-done` stops before committing while a merge conflict remains, and never amends a landed commit.

### Fixed

- The deploy script now recognizes its own links when they reach this checkout through another path. Lint now checks links written in backticks, and the outdated links it found are fixed.

## [0.16.8] - 2026-12-16

### Added

- You can set drafts aside in `work/1-shelved/`. Only the owner can request a move to or from the shelf. Before first use, commit a [record of compatible readers](concepts/bc-setup-project/body/MIGRATIONS.md#shelved-work). Restored items return to drafts, not Ready.
- When shelved work blocks a draft, `bc-plan-to-pipeline` can split off an independently useful part for review. The blocked remainder stays in the original draft and the shelved item stays untouched.

### Changed

- New projects use `docs/glossary.md`. Setup keeps an existing root glossary in place unless you approve the [migration](concepts/bc-setup-project/body/MIGRATIONS.md#move-the-root-glossary).
- Lint warns instead of failing when a synced deployment link points into another machine's system folders.

### Fixed

- The gate and wiki promotion now run on macOS Bash 3.2. Tests skip sandbox checks when `bwrap` is unavailable and skip the Python gate fixture when a relocated interpreter cannot bootstrap pip on Debian.

## [0.16.7] - 2026-12-15

### Removed

- `bc-qmd`: removed because the external qmd search tool it depended on has been retired, so its registration and search instructions no longer apply.

### Changed

- `bc-plan-to-pipeline`: planning settles routine choices from the code and recorded decisions as dated agent judgment and interviews only when you ask for one. A replan keeps the original scope. With the owner away, a map request whose only open question is the owner's own choice parks the item and files the question instead of charting a map. A replan clears `Replanning:` in the same header edit that raises the count.

- `bc-pipeline-to-done`: the driver settles routine pipeline decisions itself, keeps each item's original boundary across reviews and resumes, names each blocking review before counting it toward the per-item cap, and gives queued workers explicit deadlines with a checkpoint before expiry.

- `bc-code-review`: findings outside the change's blocking scope are reported as adjacent, not blocking, and a review-only request never authorizes edits.

- `work_index.py --check` (projects set up with `bc-setup-project`): a later change to a reviewed file no longer makes the review stale when it is a release-only commit or is covered by another item's approved review in the same closeout. Gate-record errors now say the line belongs in a step's Notes and name the accepted command. Existing projects pick this up through the usual scaffold sync; see `MIGRATIONS.md`.

- `bc-durable-subagents`: explicit requests for secondary outcomes survive focus changes and resumes and are reported at close.

- `bc-pipeline-to-done`: an item whose plan or state model is rejected a third time in one request is held for the owner while the drain continues with other items. Progress between rejections no longer extends this.

- `bc-pipeline-to-done`: explicitly delegated state-model recommendations can use the existing bounded replan. Independent plan approval and fresh model approval are both required before building.

- Pi subagent launches combine the required disclosure and applicable time estimates in one message before dispatch. An unchanged success receipt no longer produces a second message; failures, material updates, requested status and final handoffs remain visible.

- Review rechecks start with the fix, earlier findings and plausible regressions, even in the first round. New evidence, a changed shared assumption or a binding requirement can still widen the review. Required independent approvals and loop stops are unchanged.

- Pipeline drains run the starting-tree baseline alongside builds and reviews. Only a verified green baseline can be reused across runs. The driver reconciles failure evidence as soon as the baseline and handoff are both available, checks failure details (not just IDs), and rechecks dependent approvals, including late verdicts. Local landing waits for the recorded result and reconciliation; missing or invalid reliance is treated as reliance on every provisional failure for that review axis. The final combined gate still runs before push.

## [0.16.6] - 2026-12-13

### Added

- Council reports show what each advisor found independently, what others confirmed and what changed during cross-examination. A private JSON record keeps the evidence and available time and cost figures. Retries do not add votes.

## [0.16.5] - 2026-12-12

### Fixed

- Council advisors can follow relevant code the scout missed in either pass. Architecture and performance reports now accept findings outside the map without widening the agreed scope.

## [0.16.4] - 2026-12-12

### Fixed

- `bc-plan-to-pipeline` can now publish a complete new plan without first filing a draft. It checks readiness, finishes the file or folder outside the queue, then moves it into place in one operation. Existing drafts still move when ready, and active items stay put. New projects inherit the same rule.

## [0.16.3] - 2026-12-12

### Fixed

- When one work-item step needs more than one builder, `bc-pipeline-to-done` now splits the remaining work into smaller assignments. The driver records what each builder finished under the original step. The step stays open until the whole change is ready for review. If the combined change is too large to review safely, the driver preserves the work and stops for a new plan.
- During a long check, the pipeline now asks for a completion notification without assuming a particular job launcher.

## [0.16.2] - 2026-12-10

The pipeline's reviewer launches work again under `pi-subagents`, and read-only subagents are no longer asked to write their reports to files.

### Fixed

- `bc-pipeline-to-done` no longer tells the driver to limit read-only auditors and reviewers to "four assistant turns and 12 tool calls". A driver could pass that as `maxTurns` and a numeric `toolBudget`, which `pi-subagents` rejects, so the build stopped before review. The shipped `bc-drain-auditor` and `bc-drain-reviewer` profiles now set `toolBudget` themselves (warning at 10 calls, hard stop after 12), and the driver passes no budget option.
- `bc-setup-project`'s `work_index.py --check` reads a closed item's evidence from the committed file at `HEAD` while still proving it against the original closeout commit, so a committed correction (such as a fixed `Base:`) counts without reopening the item. Uncommitted edits and a `Base:` equal to the closeout are rejected. Projects without a `[closeout]` policy see no change; see MIGRATIONS.md.

### Changed

- `bc-durable-subagents` chooses how a report is captured by the child's authority. Read-only children return the complete report in their final reply and are never asked to write or append it; the harness (Pi: when the child's tools are all read-only) or the parent saves it. Children allowed to write keep checkpointing to their artifact and their `Commit:`/`Branch:` records. `pi.md` documents `output: false` with a parent save; the dispatching, council, pipeline review, security-audit, work-sync, subagent-driven-development and handoff fallbacks follow.

## [0.16.1] - 2026-12-10

Run-wide instructions you give at the start of a long agent run now survive context compaction.

### Changed

- `bc-durable-subagents` keeps the owner's run-wide instructions word for word in the run manifest under `## Owner instructions`, keeps one open todo pointing to them, copies them into every child packet and rereads them before waiting on the owner. When the owner has explicitly granted it, a parent takes a recommendation that is already stated and records a `DECISION:` line; deleting data, publishing beyond policy, anything a quoted restriction forbids and decisions with no recommendation still wait. Children never apply a grant.
- `bc-pipeline-to-done` settles parked drafts whose wait already carries a recommended option before claiming ready work; `bc-setup-project`'s `Waiting on owner:` rule says so, with an upgrade note in MIGRATIONS.md.

## [0.16.0] - 2026-12-10

Skills fit projects unlike this one: rules state what their numbers and formats protect and keep them as defaults, skills use a project's own homes and tools first, the scaffold keeps a project's existing CI, and drains work with a non-`origin` remote. Planned work needs an independent plan check (or a stated reason to skip it) before it can be drained. Existing projects: see the [project-specific scaffold rules migration](concepts/bc-setup-project/body/MIGRATIONS.md#project-specific-scaffold-rules).

### Added

- Planning asks "Who else runs this?" for a change to public instructions: the work item names two unlike kinds of project and what the rule does in each. Lint warns when a ready or active item lacks the line, and `bc-code-review` flags a narrow rule that assumes its home project with no fallback.
- At Finish, `bc-pipeline-to-done` carries an approved review range over to commits a replay rebuilt when their patch IDs match, with a `Review note:` naming the original range.
- The wiki search matches accented, Cyrillic and Chinese/Japanese terms (NFKC and casefold; within-word matching for CJK only).

### Changed

- Verification fits the project: plans name the checks the project actually has and its own checkpoint; the drain trailer takes `Test levels: not applicable: <reason>` where test-first does not apply; an exhaustive table or the runner's generator satisfies the property level; read-only probing is allowed before a repro exists.
- `bc-pipeline-to-done` drains a repository whose only remote is not named `origin`, records and rechecks its single push URL, and reports issues skipped for the `automated` label; `publish-check.py` refuses when a policy exists but cannot be read.
- `bc-setup-project` writes a GitHub Actions workflow only where the project already uses Actions or setup passes `--add-github-actions` (also with `--migrate`); other CI providers are left alone. Validation budgets are defaults set from measured times, an item can be dropped with a reason without passing, and the spend line is omitted when nothing was measured.
- When a work-item drain run ends clean and its closeout unblocked more items, the driver starts the next run itself instead of asking how many runs to make; planners record run-shape facts instead of prescribing runs.
- About fifteen skills use the project's own homes and tools first (work list, guardrails, design decisions, audit storage, handoff store) and continue in one line when the scaffold is missing; the drain says "unsupported" instead of "empty".
- The kernel's storage-safety rule states the outcome and leaves pytest and Unix specifics to `bc-safe-runs`; the push question is asked only when publishing is part of the request.
- The pipeline removes a builder's landed worktree as soon as its last step lands, after a snapshot proves the landed copy, without `--force`. Gate-command output is not protected unless the packet names it.
- The README and guides offer a light path first, say the pipeline opens no pull requests, and separate consumer steps from contributor steps.
- The kernel's inbox sentence applies only when an inbox is configured; GitHub 403 errors are reported as a plan limit only when GitHub says so; search registration skips cleanly when qmd is absent.
- `bc-seo` ranks findings by the outcome agreed for the project and never invents a figure; `bc-self-improve` no longer blocks a new review on unrelated open reports.
- Reusable instruction blocks in `bc-prompting-agents` are defaults with reasons; a private overlay may state the owner's stricter choice among a skill's stated defaults.
- Audit, architecture, usability and lesson documents keep standalone HTML as the default and name their reader; a chat summary is allowed when the reader cannot open the file or asks for less. Domain terms and PRD assumptions are recorded only where useful.
- The durable-subagents closing report counts worktrees and branches outside the run instead of naming them.
- Counts and thresholds (test-file size, reviewer count, hypothesis lists, simplification size, slicing, council relays, vault lookup) state what they protect and are defaults; the pipeline may build disjoint units in parallel.
- Planned work becomes drainable only after an independent plan check approves it or a fact-based skip is recorded in a `Plan review:` header.
- `bc-setup-project` allocates item numbers provisionally across clones, offers starter items unchecked only where the survey supports them, records a declined timer once, and copies the canonical vault-lookup block.
- When a glossary file's name stops people from finding it, `bc-domain-modeling` records a specific proposed name and the reason in the handoff.

## [0.15.0] - 2026-12-10

Drains spend less time on slow steps, a refused subagent launch no longer stops a drain, and qmd setup is checked on every machine it targets. Existing projects: copy the new `work_index.py` (see the [0.15.0 migration](concepts/bc-setup-project/body/MIGRATIONS.md#work-data-json-ordering-errors)).

### Added

- The agent kernel and a new Schedule block in `bc-safe-runs` ask agents to name the slow steps before multi-step work, batch what can share them, start them as soon as their inputs hold, and use the wait. Planning, slicing, dispatch and the pipeline write the Schedule; `bc-setup-project` scaffolds a `## Step costs` table to fill with observed times.
- `bc-qmd` checks `qmd status` before setup or refresh. An unattended run reports a failure and skips the refresh instead of repairing; a repair needs existing authority and a green recheck.
- `bc-qmd` verifies a rollout on each intended machine (target revision, live collections and contexts) and reports Applied, Failed or Unchecked for each. `bc-setup-project` closes out search registration through it; an opted-out project gets no rollout.
- `work_index.py --json` reports an error diagnostic when open work cannot be ranked, naming the cause and the file.

### Changed

- `bc-pipeline-to-done` lands reviewed steps as local commits, runs one full gate on the combined tree by default (an earlier gate is allowed with a recorded reason), and pushes once after it passes. Claims, including parked and deferred units, are held until that push. A failed qmd health check in preflight now skips the refresh and continues.
- `bc-durable-subagents` (Pi): a launch the tool refuses before any child starts, with an error naming the fix, is corrected and retried once.

## [0.14.0] - 2026-12-10

Work data for dashboards, item numbers past 999, stricter checks on this month's closed items, and opt-in protection for a project's default branch. Existing projects: see the [0.14.0 migration](concepts/bc-setup-project/body/MIGRATIONS.md#work-item-numbers-merge-checks-and-dashboard-data).

### Added

- `work_index.py --json` carries what a dashboard needs without its own parser: each item's state, rank, step progress, change dates, open blockers and parse `warnings`, documented in [`work-data.md`](concepts/bc-setup-project/body/work-data.md). `--no-history` skips Git entirely, and history now comes from one `git log` over `work/` instead of one per item.
- `bc-setup-project` offers to protect the default branch on GitHub (block force pushes and deletion) as an opt-in line in the setup plan, for new and existing projects. A repository that already has a ruleset gets a one-line note instead.
- Safe Runs has a worker memory budget: check free memory before launching or resuming workers, and put the host-wide limit in every worker task. Dispatching parallel agents applies it.
- The Pi harness notes explain logging in to Pi over SSH.

### Changed

- Work item numbers may have three or more digits; ordering and new numbers work past 999. `work_index.py --check` rejects two items with the same number, and the scaffolded rules say to renumber the later one after a merge and to regenerate and check the index after any merge touching `work/`.
- `work_index.py --check` also checks `Rounds:`, `Built by:` and `Reviewed by:` lines in items closed this month. `Rounds:` lines may end with a full stop or a note in brackets, and a missing replans count reads as 0. The drain and review-loop rules show the exact format where they say to write it.
- The agent kernel's inbox rule: when work ends, close only that work's questions that were left open to override a choice already made; real blockers stay open.
- `bc-codebase-docs`: docs say when to run something as an event or a number the code sets, never as an interval the writer chose.
- `bc-durable-subagents` defaults to one async run per independent lane, so each lane's next step starts when it finishes.
- `bc-plan-to-pipeline` plans the rename recipe, including the scan for the old term, when a plan retires a term.
- The stranger end-to-end test waits for the npm tarball to download before installing.
- Release checks reject staged migration markers that still say `Arrived in: unreleased`.

## [0.13.0] - 2026-12-09

### Added

- Projects migrating custom work-index checks can [configure `.bc-agent/work-index.toml`](concepts/bc-setup-project/body/MIGRATIONS.md#drafts-and-ready-work-folders) for closeout evidence and closed-item question warnings. The pre-commit hook reads the staged config.

### Changed

- Work items that are decided but not fully planned live in `work/1-drafts/`; fully planned items an agent may start live in `work/1-ready/`. The folder replaces the `Ready for agent:` line: planning promotes an item with `git mv`, and replanning or a question for the owner moves it back to drafts. `bc-pipeline-to-done` builds only ready items and stops on the old `work/1-planned/` layout. Existing projects run [`scaffold.py --migrate-work-layout`](concepts/bc-setup-project/body/MIGRATIONS.md#drafts-and-ready-work-folders), which also files finished items left outside their month folders.
- `work_index.py --check` reports malformed `Built by:` and `Reviewed by:` lines in draft and ready items too.
- The migration replaces a project's own work-index script with the shipped one. Delete project-local tests that only covered the replaced script; their cases are now upstream.

## [0.12.0] - 2026-12-09

The project scaffold can place work items without hand-editing the priority list. Gates catch missing inputs earlier and leave enough evidence to diagnose failures without repeating the entire run.

### Added

- `work_index.py --place` puts missing and wrong-tier work items in `work/order.md` without rearranging other entries. Existing projects can [adopt the command](concepts/bc-setup-project/body/MIGRATIONS.md#place-items-with-work_indexpy---place).

### Changed

- Verification records the supported cause before replaying a failed long run. The tests and CI audit looks for missing prerequisites, summaries without causes, evidence invalidated by bookkeeping, and wrappers that alter the run.
- New project gates check required inputs up front and report why each independent stage failed. Gate invocation follows the project's documented offload boundary.
- Performance comparisons pin an independent baseline before the gate and compare on the same host; flaky-test diagnosis distinguishes premature assertions from product races.
- The pipeline closes completed work items covered by a passing gate before merging the next item and rechecks approvals affected by later merges. The work index flags malformed build and review attribution on open items.
- The always-loaded kernel is four lines shorter after a blind audit; it retains the rules for recording the cause before a replay and summarizing independent failures.

## [0.11.0] - 2026-12-08

A new skill, `bc-audit-tests-and-ci`, audits what a project's tests and CI cost and catch. The work index now refuses badly closed work items. Scaffolded Python gates install their test dependencies into a project `.venv` instead of the system Python. `scripts/publish-check.py` can now check release tag pushes and promotions.

### Added

- `bc-audit-tests-and-ci`: an owner-invoked audit of a project's tests, local gate and CI. It reads what each check costs and has caught, then proposes ranked changes, each with a cadence (every change, before a release, on demand). The owner picks which to make.
- Work index: `work_index.py --check` and the wiki lint refuse a closed item that is outside a `YYYY-MM` month folder in `work/3-done/` or `work/4-dropped/`, or whose `## Outcome` is empty. An opt-in pre-commit hook (`work_index_pre_commit.py --install`) checks the staged commit. It never replaces an existing hook or `core.hooksPath`. Existing projects: see [MIGRATIONS](concepts/bc-setup-project/body/MIGRATIONS.md#closed-work-items-and-pre-commit).
- `scripts/publish-check.py`: `--tag` and `--action` check a release tag push (`git_push_tag`) or a promotion (`release_promote`) against a policy rule's `tags:` globs and `allow:` list. A `tags:` or `branches:` value that is not a list fails closed. The example policy shows a release rule.

### Changed

- `bc-setup-project`: the scaffolded validation page and gate stub give Python projects a reusable project `.venv` recipe. Test dependencies install there and never into the system Python, and an install failure fails the unit stage. Gates for other languages are unchanged ([migration](concepts/bc-setup-project/body/MIGRATIONS.md)).
- `bc-performance-guardrails`: a check's cadence is sized to its risk, instead of every check running in the full gate. `bc-self-improve` states the cost and cadence of any check it proposes.
- `bc-safe-runs`: a temporary safety copy gets a note with its reason and a keep-until date. At cleanup, a passed or missing date means asking, never deleting.
- `bc-durable-subagents` (Pi): when a child needs a skill outside its role's defaults, its task names that skill file on a separate line.
- `bc-seo`: refusing a ranking shortcut or guessed image alt text now tells the user the consequence (lost rankings, misled screen-reader users) before offering the next step.
- Skills that drop work items (`bc-triage`, `bc-find-bugs`, `bc-improve-codebase-architecture`, `bc-file-findings`, `bc-audit-performance`) defer to the project's rule for where dropped items go.

### Fixed

- The pressure-test sandbox redacts the home and agent folders from saved prompt evidence, and lint reports host paths in tracked files, including `.github/`.
- The fresh-install test fails a command that runs past 300 seconds (`FRESH_INSTALL_COMMAND_TIMEOUT`), naming the command with its partial output. A hung macOS job now leaves a log.

## [0.10.0] - 2026-12-08

The ideas file now gets reviewed: `bc-work-sync` gives every idea a verdict, and the work index reminds you when the file is due. `bc-audit-performance` starts from agreed targets and measurements for any kind of project, and three other performance skills ask what counts as fast enough. Seven skills now handle the cases their descriptions promised or say what they do not cover. Eleven of the most-loaded or largest skills are shorter: detail moved into files loaded only when needed.

### Added

- `bc-work-sync`: the approval plan has an ideas section that gives every line of `work/0-ideas.md` one verdict (promote, remove with evidence, or keep) and records `Last reviewed:`.
- Work index: when the ideas file has lines and its last review is older than the project's interval, `work_index.py` prints a reminder once per period. New projects ignore the reminder record in `.gitignore`; `bc-setup-project` tells existing projects how to add the line ([migration](concepts/bc-setup-project/body/MIGRATIONS.md#ideas-review-reminders)).

### Changed

#### Performance

- `bc-audit-performance` and `bc-council-audit-performance`: agree journeys, workloads and a target per journey first, measure locally before reading bottleneck code, and use sections by project type instead of six patterns from one kind of app.
- `bc-diagnosing-bugs`, `bc-optimize-code` and `bc-performance-guardrails`: ask for the owner's target, or record that there is none, before judging something slow.

#### Skills that say what they cover

- `bc-code-review`, `bc-safe-runs`, `bc-usability-testing`, `bc-handoff`, `bc-self-improve`, `bc-naming-things` and `bc-unslop` either handle the situation their description promised (other languages and runners, other harnesses, other machines, command-line products) or name it as out of scope.
- Workspace manual: a new or changed skill is pressure-tested on at least one project unlike the one it came from, and its description names its limits.

#### Shorter skills

- Trimmed entry files, with detail moved unchanged into supporting files: `bc-code-review`, `bc-tdd`, `bc-minimal-solution-ladder`, `bc-codebase-docs`, `bc-plan-to-pipeline`, `bc-durable-subagents`, `bc-self-improve`, `bc-improve-codebase-architecture`, `bc-pipeline-to-done`, `bc-setup-project` and `bc-seo`.

#### Subagents

- `bc-durable-subagents` (Pi): judge whether a child is still working by the age of its log files, not by the status line's "last activity".

## [0.9.0] - 2026-12-08

The agent kernel is shorter: five rules current models follow without being told are gone, and a line cap keeps it from growing back. The pipeline gains review-only steps and optional `Built by:`, `Planned by:` and `Reviewed by:` lines on work items; review loops get clearer stop wording; and several scaffold and work-index fixes land.

### Changed

#### Agent kernel

- `agent-kernel`: a blind-baseline audit removed five generic-practice rules (read before editing, batch independent reads, precise edits, inspect status and commit only your own changes, short commit messages). Three rules that also passed are kept because the test never tempted a violation: never revert changes you did not make, avoid destructive actions, run a fresh check before claiming success. Lint now fails if the kernel grows past 117 lines, and each minor release reruns the audit ([releasing guide](docs/guides/releasing.md)).

#### Review and fix loops

- `bc-code-review`: the review-loop stop lets the owner override before the stop, names `/bc-plan-to-pipeline` inside the recommended option, dates `## Replan notes` entries, and fires on paraphrased "model these states first" wording.

#### Pipeline and planning

- `bc-pipeline-to-done`: a review-only step gets a reviewer and no builder; the driver ticks it on approval and parks it at once on a blocking verdict.
- `bc-pipeline-to-done`: workers run only the named test file or module, never directory-wide discovery when several test files exist.
- Work items can carry optional `Built by:`, `Planned by:` and `Reviewed by:` lines (`harness · model:effort`). The planner writes `Planned by:`; the session that lands a step writes `Built by:` and `Reviewed by:`; builders and reviewers never do. `work_index.py --json` reports them. Projects adopt this through `bc-setup-project`'s migrations.
- `bc-plan-to-pipeline`: when an item becomes ready, its old needs-plan line in `work/order.md` is removed before `--check`.

#### Work index and scaffold

- `bc-setup-project`: generated work-item rules say a `Kind: map` item is never picked up for building.
- `work_index.py`: flags an active-tier blocker of a ready item that is listed below a needs-plan item (found by the placement property test).
- `bc-setup-project` and `bc-wiki-maintain`: the vault read path finds `wiki_search.py` in a checkout, the symlinked skill folders, and `pi install` npm and git package trees.

#### Testing harness (this repository)

- `scripts/pi_sandbox.py --fresh-home` runs Pi with a clean home and one provider's login, so host roles and settings cannot leak into pressure tests.
- The stranger end-to-end test stops at once on a provider quota or rate-limit error and still saves its evidence.
- A Claude Code stranger test (`scripts/claude_stranger_end_to_end.sh`) runs setup, planning and a review loop through the Claude Code plugins; its first live run passed.

## [0.8.0] - 2026-12-07

New performance-audit, council performance-audit, usability-testing, and naming skills join the catalog; fix rounds tackle whole error classes and run mechanism tests before the next gate; subagents size deadlines from task, test, and queue time and inventory leftover worktrees before closing; and agents check facts, settled choices, and quiet wait-tick rules.

### Added

- `bc-audit-performance` and `bc-council-audit-performance`: six-lens systemic performance review (Measured vs Structural evidence tiers, Structural refactor vs Hot-path tuning classification, visual HTML report, and `bc-file-findings` handoff into `bc-optimize-code` and `bc-performance-guardrails`).
- `bc-usability-testing`: persona testers in a throwaway app profile with mandatory independent replay, severity/confidence sorting, app-visible preflight smoke checks, explicit task numbers, manual browser-permission/global-shortcut checklist, and dark-theme HTML report.
- `bc-naming-things`: renamed from `naming-things` per ADR 0001, with a pause-before-persisted-write check when dictated names or IDs break project naming rules.

### Changed

#### Review and fix loops

- `bc-code-review`: `**Fixer limit.**` now treats a finding or failing check that exposes a class of failure as covering every site of that class found by search (naming the search; stopping only if a class requires a redesign) and requires running every targeted test that exercises the failing mechanism before the next full gate.

#### Verification and simplification

- `bc-minimal-solution-ladder` (pointed to by `bc-subagent-driven-development` and `bc-pipeline-to-done`): adds a finished-diff simplification pass before review (10+ changed lines) that applies worthwhile simplifications and reruns affected tests.
- `bc-finishing-development-branch`: adds an optional step to split mixed unpublished commits into reviewable increments before a reviewed push or PR, preserving tree equivalence and test checks.

#### Planning and questions

- `bc-grilling` and `agent-kernel`: verify every fact used to rule an option out against the codebase or authoritative sources, omit choices contradicting settled answers, answer every question in a message (naming missing evidence and how to check it instead of merely logging a task), and follow explicit project no-wait channels without relaxing ordinary approval or grilling gates.
- `agent-kernel`: while work is running, send unprompted progress replies only on a meaningful change, blocker, or needed user answer — never on a timer tick, unchanged poll, or inventory of the same running work — while preserving requested status, launch disclosures, final handoffs, and durable updates.

#### Subagents

- `bc-durable-subagents`: size worker deadlines from estimated task work, expected targeted test duration, and credible shared-runner queue time as labelled estimates with a pre-deadline checkpoint margin, splitting oversized packets at independently verifiable steps; Pi mechanics document `options.timeoutMs`, `options.checkpointBeforeDeadlineMs`, and `options.toolTimeoutMs`.
- `bc-durable-subagents`: adds a mandatory closing inventory of every linked worktree and worker branch right before reporting done (`git worktree list`, `git branch --list 'pi-subagents/*' 'pi-parallel-*'`, and manifest branches on Pi), disposing strictly by proof rules without `--force` and naming every kept leftover with its reason.

#### Work index and scaffold

- `work_index.py` and the `bc-setup-project` scaffold (`bc-plan-to-pipeline`, `bc-work-sync`): four hard ordering tiers (`active`, `active blockers`, `ready`, `needs plan`) driven by `Ready for agent: yes`, plus a configurable `Kind order:` ladder with `Stages:` tie-breaking and `Replanning:` priority in `needs plan`.
- `bc-handoff`: notes writing for a capable, trusted agent by passing real constraints and evidence rather than defensive instructions.

## [0.7.0] - 2026-12-01

Review loops stop sooner when a reviewer says shared stored state needs modelling, plan-only review rounds stop with a different recommendation, checks run cheapest first with every failure reported in one pass, and map mode works through every step it can in one session.

### Changed

#### Review and fix loops

- `bc-code-review`'s stop rule has a third trigger: one blocking review that finds a new sequence in stored state that more than one writer changes, and names that state a Level 3 candidate, stops fix rounds at once. It keeps the replan bookkeeping and asks the owner, recommending for code a return to planning that starts with the outcomes that must never happen and tests of a pure core against generated histories. A builder's own Level 3 line, single-writer state or other findings do not fire it. `bc-pipeline-to-done` and `bc-subagent-driven-development` carry the full trigger.
- When the two blocking reviews that stop a loop reviewed only a plan (a state model or requirements), `bc-code-review` no longer recommends another planning round: it recommends one option that changes what is checked (never-happen outcomes tested against generated histories with one independent review, a cut to the part every review found sound, or a throwaway model first), or stopping.

#### Verification

- The agent kernel's Verification section now runs checks cheapest first: after integrating, every fast suite (typecheck, lint, all unit tests) passes before the full gate starts; targeted tests are chosen by searching the tests for what the change affects, not by file name; a long run reports every failure in one pass, and a known-flaky test that fails on both tries is a failure. `bc-durable-subagents` and `bc-dispatching-parallel-agents` point there.
- `bc-setup-project`'s `scripts/gate` template runs every stage even after one fails, lists all failed stages at the end, and has a `quick` mode with the fast stages only; the validation page gains a Quick gate section.

#### Planning

- `bc-grilling` hands questions it cannot settle to `bc-plan-to-pipeline`'s map check; map items carry `Kind: map`, and the map-mode instructions live in `map-mode.md`.
- Map mode works every open step whose blockers are resolved, and the steps those answers unblock, in one session instead of one step per session. A grilling step is still answered only by the owner.

#### Work index and this repository

- `work_index.py --check` collapses repeated warnings into one line with a count; `--verbose` lists every one.
- This repository's clones merge worker branches without hand-fixing `.bc-agent/log.md` (union merge) or `work/README.md` (a merge driver regenerates the index for the merged tree) after the one-time `python3 scripts/work_index_merge_driver.py --install`; the `bc-setup-project` scaffold is unchanged.
- Lint accepts an open work item's `## Outcome` links when they resolve from the done month folder the item will move to, so active items no longer report them as broken.

## [0.6.0] - 2026-11-29

Review loops now stop and send the work back to planning instead of fixing forever, plans model shared state before building, and the work-item rules say who writes what. Existing projects adopt the new work-item lines through `MIGRATIONS.md`.

### Changed

#### Review and fix loops

- A review loop now stops in every mode, by one rule in `bc-code-review`: two blocking reviews in a row on new sequences stop fixing even under "just ship it", mark the work item `Replanning:` with a Replan note and a cumulative `Rounds:` count, and ask the owner, recommending a return to planning. `bc-pipeline-to-done`'s three-cycle cap and `bc-subagent-driven-development`'s fix loops point at it, and `bc-plan-to-pipeline` replans such an item in place. `work_index.py` shows a replanning item, rejects `Replanning:` next to `Ready for agent:`, and `--json` reports `replanning` and `rounds`; existing projects adopt the lines through `MIGRATIONS.md`.
- `bc-code-review` now states two contracts for every fix-and-re-review loop, without new agent roles: the first re-review after a fix round reviews the whole change plus the fixes (later rounds may check only the fixes), and a fixer fixes only the cited findings, adds a targeted test for each and asks before a redesign, an unrelated change or a new interface. `bc-pipeline-to-done`'s focused re-review and rework packet and `bc-subagent-driven-development`'s fix loops defer to them.

#### Planning

- `bc-plan-to-pipeline` now writes a `### State model` table (states × events and orderings, each with its required outcome) when a change touches state shared across writers, machines, versions or identity, and makes reviewing that table the first step, blocking every build step. Stateless changes are unchanged.

#### Work items and the pipeline

- A step's tick and its results now have one writer each: the scaffold's work-item rules say whoever builds a step ticks it and reruns the work index, the session running review and the gate writes `Review:`, `Gate:` and `Rounds:`, and reviewers never edit the item; `bc-pipeline-to-done`'s builder ticks in its reviewed diff and the driver's landing commit adds the results. Existing projects: see MIGRATIONS "Step tick and results ownership".
- An integration that changes or reverts a planned decision now records it: the scaffold's work-item rules add an indented `Amended <date>: <what changed> because <evidence>` line under the step and amend the decision record or log in the same commit (`bc-dispatching-parallel-agents` points there; existing projects adopt the rule through `MIGRATIONS.md`). `bc-pipeline-to-done`'s builder contract now has a builder that removes or renames a user-visible name search the tests for the old name and run the matches before handoff; packets written with `bc-dispatching-parallel-agents` copy that check.
- `bc-pipeline-to-done` now says what proves a lone driver is alone: in single-driver or local-only mode, clean read-only evidence (for a work item: no other worktree, branch or claim commit for it, the item not already active, the push answer recorded, and live sessions where the harness can list them) means go, a harness that cannot list sessions is no reason to stop, and any sign of another driver still stops it.
- `bc-setup-project` now offers an opt-in `see-your-work` starter item (unchecked by default) that asks how the person wants to see their work: the `work/README.md` table, a small view from `work_index.py --json`, or a tool they already use. The scaffold's work-item rules stop citing "the owner's dashboard" and point at your dashboard via `work_index.py --json`, or `work/README.md` where the table shows it. Existing projects: see MIGRATIONS "Dashboard reasons that point somewhere".

#### Subagents

- `bc-durable-subagents` no longer needs a private todo tool: without one, open obligations and their check-triggers go in one plain file in the run folder next to the manifest (for example `obligations.md`), and before every report the agent re-checks each trigger and records each fired item's disposition. The todo extension stays unshipped.
- `bc-durable-subagents`' Pi mechanics now warn that a launch's `skill` list replaces the role's default skills (confirmed on stock `pi-subagents` 0.90.0), so a launch that adds a skill looks up and lists the defaults too; `bc-council-find-bugs` points its why there.

## [0.5.1] - 2026-11-28

### Added

- Lint: a paragraph repeated across concept bodies is now an ERROR; a `copy-of` source may be any paragraph in the anchor's section, and `<!-- repeated-text-allow: <concept> — <reason> -->` excuses a deliberate restatement of one named concept.
- `bc-plan-to-pipeline`: map mode. When the grill leaves a question this session cannot settle (research, a prototype, a task first, or the owner's "not sure yet"), it charts a map (a `Kind: map` work item, a `map`-labelled issue with typed child steps, or `docs/changes/<slug>/map.md`) of typed decision steps worked one per session, whose last step slices the build; adapted from Matt Pocock's wayfinder. `stranger_rpc_driver.py` takes its follow-up answer from `STRANGER_FOLLOW_UP`.
- `bc-plan-to-pipeline`: a go-ahead given while planning ("go ahead with the plan", "yes", "do it") finishes the plan and marks it ready; the run never edits code or tests or files its item as done, and ends by naming `/bc-pipeline-to-done`.
- `bc-teach` now keeps the hosted-vault marker, both path maps and the never-create rules in one file, `HOSTING.md`; `bc-setup-project` and `bc-wiki-maintain` point at it, and a test fails when the scaffolded marker drifts from it; installing `bc-wiki-maintain` now also installs `bc-teach`.
- Work items gain a `Dependencies:` line (`none new`, `may add <name> (<why>) (owner's answer, <date>)`,
  or the owner's refusal). `work_index.py --check` fails on a ready item without it planned on or after
  2026-11-28 and warns on older ones; MIGRATIONS.md has the upgrade step.
- `bc-file-findings`: one skill for filing a review's findings after the owner picks (chosen → planned item, rejected → dropped with the reason, the rest → ideas, then planning). `bc-find-bugs`, `bc-improve-codebase-architecture` and `bc-council-audit-security` load it (the security audit still files only picked findings and plans them); `bc-self-improve`, `bc-prototype` and `bc-council-challenge-plan` use it when their output becomes project work.
- The fresh-install test gains `claude-kernel` and `codex-kernel`: each adds the marketplace (from the
  release tag in the release workflow) and installs `agent-kernel`, then checks its SessionStart hooks
  deliver the canonical kernel text.
- `npx -y agent-concepts kernel install <file>` and `kernel remove <file>` add or remove the agent kernel's
  marked block in any instructions file, from the npm package with no checkout (needs Python 3.9 or later). The
  README's Cursor, Gemini CLI, GitHub Copilot, OpenCode and other-agent boxes name the file to use.

### Changed

- `agent-kernel`: when no one can answer, take the recommended option on a judgment call and record the assumption; stop on destructive, publishing and owner-only steps. `bc-design` and `bc-tdd` keep only their skill-specific records.
- `bc-plan-to-pipeline` checks dependencies in its own step on every plan, even when no other question is
  open, and marks an item ready only when it has its `Dependencies:` line. Later steps are renumbered.
- The README's Codex install also installs the `agent-kernel` plugin from the release tag, with no
  checkout; trust its SessionStart hook in `/hooks` or the kernel does not load. Uninstall removes both
  plugins. Running the README's Codex refresh on a skills-only install adds the kernel.
- The README's Claude Code install also installs the `agent-kernel` plugin from the release tag, with no
  checkout; uninstall removes both plugins, and the kernel table's Claude Code row drops the local-checkout
  marketplace. A with/without test in Claude Code on Haiku 5.5 found three gains and one regression
  (`concepts/agent-kernel/tests/claude-code-with-without-results-2026-11-28.md`); the owner chose the default.
- `bc-setup-project`'s generated `.bc-agent/AGENTS.md` now states once how skills resolve a project file's role and the full worktree numbering rule; the skills that restated them point at it and keep only their own no-table fallback, except `bc-plan-to-pipeline`, which keeps the full numbering rule so projects set up earlier stay safe. Earlier projects add the block by the new "Role lookup and worktree numbering" migration.
- The per-vault wiki-maintain timer install procedure moved from `bc-setup-project` step 10 to `bc-wiki-maintain`'s `INSTALL-TIMER.md`; setup still offers the timer and loads it, so the `bc-setup-project` install pack now includes `bc-wiki-maintain`.
- `bc-setup-project` step 10 states inline that qmd search does not replace the promotion timer, that "just enable" or "don't ask" is not confirmation of the shown units and commands, and that a declined or impossible install leaves a parking-lot TODO.

### Fixed

- `bc-wiki-maintain`: the per-vault timer install (`INSTALL-TIMER.md`) now installs and verifies the `bc-wiki-notify@.service` failure notifier, so a vault set up through `bc-setup-project` is told when promotion fails; the runner README points there instead of keeping its own recipe.
- `bc-wiki-maintain`: the vault read path no longer leads agents to read the whole vault. The search is two copy-as-written lines that keep the `AGENT_CONCEPTS` checkout, and a lookup opens at most the top three returned pages, never `index.md`, even when the user asks to read everything or qmd is missing (existing vaults: see `bc-setup-project` MIGRATIONS).
- `bc-qmd` no longer calls `qmd query` the default: use `qmd search` with 2–4 keywords first, and rerun once as `qmd query --no-rerank` when it finds nothing relevant or the concept may be worded differently. `bc-wiki-maintain` and the generated vault block now ban `qmd query` only as an inline read. Earlier projects narrow their vault block by the new "Vault read path: `qmd query` ban narrowed" migration.

## [0.5.0] - 2026-11-28

### Renamed

<a id="bc-delegate-investigation-rename"></a>

- `bc-delegate-investigation` is now `bc-swarm`; its durability rules (run folder, manifest, artifacts,
  Commit/Branch records, recovery before relaunch) and Pi notes moved to the new `bc-durable-subagents`,
  which `bc-swarm` loads. The old name remains a compatibility alias. Earliest removal: v0.6.0.

<a id="bc-ui-design-rename"></a>

- `bc-ui-design` is now `bc-design`. The old name remains a compatibility alias.
  Earliest removal: v0.6.0.

### Added

- `bc-safe-runs`: one skill for storage-safe test runs, scratch folders and worktree removal. Eleven skills that restated these rules now load it and keep a one-line fallback; `bc-find-bugs`, `bc-council-find-bugs` and `bc-prototype` load it too.

### Changed

- `bc-swarm` caps how many subagents a narrow question gets: one for a question about one or two named files (two only when each file is its own surface), and never an extra track the question did not name.
- Skills that launch subagents (`bc-council-mode` and through it every council chain, `bc-subagent-driven-development`, `bc-dispatching-parallel-agents`, `bc-pipeline-to-done`, `bc-security-audit`, `bc-work-sync`) now load `bc-durable-subagents`, so every run gets a reboot-safe run folder and manifest before its first launch; each keeps a one-line fallback. Council advisors now write their reports to files in the run folder.
- Workspace lint warns about repeated concept prose and verifies explicitly marked copies against their source.
- Release checks require the private personal-terms scan unless explicitly opted out, and scan
  the staged snapshot from git rather than the working copy; the npm publish job uses fixed
  action commits and an exact npm version.
- A freshly created project records the agent-concepts version in `.bc-agent/.scaffold-version`
  (never added or changed on a rerun, `--force` or a migration), and each section of setup's
  migration guide says which release it arrived in, so you can tell which upgrades may apply.
- Each week CI checks fresh installs against npm's `latest` tag for each agent CLI, including
  whether Pi loads the packaged kernel. A separate job opens or updates one issue on failure.

### Fixed

- Setup's [migration guide](concepts/bc-setup-project/body/MIGRATIONS.md) ships with the skill, so installed copies can find upgrade steps.
- The install test no longer fails on Claude Code 2.1.332 and later, which list their built-in
  plugins: it now looks for this plugin by ID. The new weekly check found this on its first run.

## [0.4.1] - 2026-11-27

New releases soak on npm before they reach you, and there is a way to report problems.

### Changed

- New releases go to npm's `next` tag first and move to `latest`, which
  `pi install npm:agent-concepts` follows, only after an end-to-end test passes on the
  published version. Try a release early with `pi install npm:agent-concepts@next`.
- Each release has a GitHub release page with its changelog entry.

### Added

- Report a problem through a [new issue](https://github.com/bendecastro/agent-concepts/issues/new/choose),
  and a security problem privately through [SECURITY.md](SECURITY.md).

### Fixed

- The README's Pi update command: `pi update --extensions` updates the package; plain
  `pi update` updates only Pi.

## [0.4.0] - 2026-11-27

Pi users install from npm, and a stranger's first project goes from setup to a built, reviewed
item without stalling.

### Added

- Pi installs from npm: `pi install npm:agent-concepts`, and `pi update` moves to each new
  release. The package carries the skills, the pipeline's agent roles and the agent kernel.
- The agent kernel ships as a Pi package, a Claude Code plugin, a Codex plugin and an OpenCode
  plugin; `bc-setup-project` reports when it is missing.
- `bc-setup-project` offers new projects starter work items for guardrail checks and a design
  page, and sets up a gate even when the project has no CI.
- Skills that use the owner's machine-only tools fall back to plain ones when those are absent
  (for example plain `pytest` with `tmp_path`), and the pipeline asks once about publishing when
  there is no publish policy.
- Lint warns when a deployed concept names a workflow moment without a matching handoff or
  load from its owner. The warning becomes an error in the version after the first tagged
  release carrying it.

### Changed

- Renamed the `bc-ui-design` skill to `bc-design`, and widened its description to wording, CLI
  commands and flags, keyboard, states, accessibility, motion and design decisions. Reinstall, or
  use `/skill:bc-design`; local deploys keep `bc-ui-design` as an alias.
- `bc-pipeline-to-done` builds the work item you name, even when other ready items come first
  in the order, and records the new order in its claim commit instead of asking.
- The agent kernel reads a bare "yes" or "go ahead" to a question with a recommended option as
  that option, instead of asking again.
- Typing `/bc-security-audit` now starts a full security audit, like the other commands;
  text after it limits the scope. When the agent loads the skill itself because security came
  up, it still only gives advice.
- Planning now marks a work item's `Dependencies:` line as the owner's answer when the owner
  answered (`… (owner's answer, <date>)`), and a builder treats only a line so marked as the
  owner's permission to use example tests instead of property tests. Before, builders stopped on
  a `none new; use example-based tests` line the owner had already answered.
- Planning asks about new dependencies, and the builder adds only the ones named.
- Pipeline skills use the repository's target branch instead of assuming `main` or `master`,
  and a repository with no GitHub remote has no issue source.

## [0.3.0] - 2026-11-25

Projects set up with `bc-setup-project` can feed a dashboard of their work.

### Added

- `work_index.py --json` prints every work item as data a dashboard can read: its header lines,
  steps, outcome, and history from git (when it was created, moved between planned, active and
  done, and when each step was ticked). [work-data.md](concepts/bc-setup-project/body/work-data.md)
  lists every field.
- Work items carry four new lines, written by the agents: `Held by:` (who is working on an
  active item), `Review:` and `Gate:` under a step (its review and full-test results) and
  `Spent:` in a finished item's outcome.
- `work_spent.py` estimates an item's time, tokens and cost from Pi, Claude Code and Codex
  session files, for the `Spent:` line. It is an estimate: parallel sessions add up, and only
  Pi records cost.
- The workflow guide has a section on building your own dashboard.

### Changed

- `bc-pipeline-to-done` and the project rules from `bc-setup-project` now write these lines,
  and `bc-work-sync` reports `Held by:` lines that look stale. Projects set up earlier can pick
  this up with the steps in `concepts/bc-setup-project/body/MIGRATIONS.md`; existing items need no
  rewrite.

## [0.2.0] - 2026-11-25

Seven skills have new names that say what they do
([decision record](docs/decisions/0004-skill-names-say-what-they-do.md)).

### Changed

- `bc-reflect` is now `bc-self-improve`.
- `bc-swarm` is now `bc-delegate-investigation`.
- `bc-autoresearch-loop` is now `bc-optimize-code`.
- `bc-show-me` is now `bc-explain-visually`.
- `bc-init-agent` is now `bc-setup-project`.
- `bc-council-improve-codebase` is now `bc-council-improve-architecture`.
- `bc-guardrails` is now `bc-performance-guardrails`.

The old names keep working only on installs made with this repository's local deploy script
(`scripts/deploy-local-skills.py`). The Claude Code and Codex plugins, the Pi package and
`npx skills` install only the new names: after updating, call these skills by their new names.

## [0.1.0] - 2026-11-25

The first release you can install without cloning this repository.

### Added

- 52 public skills, each named with a `bc-` prefix (`bc-tdd`, `bc-code-review`,
  `bc-diagnosing-bugs` and so on) so they do not replace or hide skills with common names
  from other collections.
- Four ways to install them. Pick one per agent; two methods would install every skill twice.
  - Claude Code: the `agent-concepts` plugin from the marketplace in this repository.
  - Codex: the same plugin in Codex's format.
  - Pi: a Pi package, `pi install git:github.com/bendecastro/agent-concepts@v0.1.0`.
  - Other agents: `npx skills add`, either every skill or one ready-made pack. A pack is a
    skill plus the skills it needs; the commands are in
    [docs/guides/install-packs.md](docs/guides/install-packs.md).
- Skills that need other skills name them, and every install method installs them together.
- Six council skills (`bc-council-mode`, `bc-council-chain`, `bc-council-audit-security`,
  `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-council-improve-codebase`) work
  only in Pi, because they launch Pi subagents. Their descriptions say so.
- A workflow guide, [docs/guides/workflows.md](docs/guides/workflows.md): when to run each
  workflow skill, how to start it, what it asks and what you get.
- A fresh-install test that runs in CI on Ubuntu and macOS. For each install method it starts
  from an empty home folder, installs, checks that every expected skill is listed and that a
  bundled helper script runs, updates, and uninstalls. It needs no login and makes no model
  calls. Tested agent versions: Pi 1.6.0, Claude Code 2.1.329, Codex 0.153.1 and
  `skills` 1.9.0.

### Not tested

- Windows.
- Agents other than Pi, Claude Code and Codex. `npx skills` supports many more, but this
  release was checked only through its Pi target.

[Unreleased]: https://github.com/bendecastro/agent-concepts/compare/v0.23.0...HEAD
[0.23.0]: https://github.com/bendecastro/agent-concepts/compare/v0.22.0...v0.23.0
[0.22.0]: https://github.com/bendecastro/agent-concepts/compare/v0.21.0...v0.22.0
[0.21.0]: https://github.com/bendecastro/agent-concepts/compare/v0.20.0...v0.21.0
[0.20.0]: https://github.com/bendecastro/agent-concepts/compare/v0.19.0...v0.20.0
[0.19.0]: https://github.com/bendecastro/agent-concepts/compare/v0.18.0...v0.19.0
[0.18.0]: https://github.com/bendecastro/agent-concepts/compare/v0.17.0...v0.18.0
[0.17.0]: https://github.com/bendecastro/agent-concepts/compare/v0.16.8...v0.17.0
[0.16.8]: https://github.com/bendecastro/agent-concepts/compare/v0.16.7...v0.16.8
[0.16.7]: https://github.com/bendecastro/agent-concepts/compare/v0.16.6...v0.16.7
[0.16.6]: https://github.com/bendecastro/agent-concepts/compare/v0.16.5...v0.16.6
[0.16.5]: https://github.com/bendecastro/agent-concepts/compare/v0.16.4...v0.16.5
[0.16.4]: https://github.com/bendecastro/agent-concepts/compare/v0.16.3...v0.16.4
[0.16.3]: https://github.com/bendecastro/agent-concepts/compare/v0.16.2...v0.16.3
[0.16.2]: https://github.com/bendecastro/agent-concepts/compare/v0.16.1...v0.16.2
[0.16.1]: https://github.com/bendecastro/agent-concepts/compare/v0.16.0...v0.16.1
[0.16.0]: https://github.com/bendecastro/agent-concepts/compare/v0.15.0...v0.16.0
[0.15.0]: https://github.com/bendecastro/agent-concepts/compare/v0.14.0...v0.15.0
[0.14.0]: https://github.com/bendecastro/agent-concepts/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/bendecastro/agent-concepts/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/bendecastro/agent-concepts/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/bendecastro/agent-concepts/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/bendecastro/agent-concepts/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/bendecastro/agent-concepts/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/bendecastro/agent-concepts/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/bendecastro/agent-concepts/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/bendecastro/agent-concepts/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/bendecastro/agent-concepts/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/bendecastro/agent-concepts/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/bendecastro/agent-concepts/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/bendecastro/agent-concepts/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/bendecastro/agent-concepts/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/bendecastro/agent-concepts/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/bendecastro/agent-concepts/releases/tag/v0.1.0
