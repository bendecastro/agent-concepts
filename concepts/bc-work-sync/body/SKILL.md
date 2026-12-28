---
name: bc-work-sync
description: Maintain the scaffolded work index by bringing a project's work/ folder in line with its own docs — review ideas, find planned work with no item, finished or stale items, missing stages and links by path, show one plan, and write only after the owner answers it.
disable-model-invocation: true
argument-hint: "[optional focus, e.g. a stage or a doc]"
---

# Sync work items with the project's docs

The project's docs say what is planned; `work/` should show the same. This skill finds where they disagree, shows the owner one plan, and changes `work/` only after the owner answers it.

If `~/.config/agent-concepts/overlays/bc-work-sync.md` exists, read it for this machine's tool names.

## Gate: plan first, write nothing until the owner answers

```
- Read, then show ONE plan in chat in the format of PLAN.md. Do not create, edit, move,
  number or commit anything before the owner has answered that plan.
- "Just do it", "skip the plan", and "delete the old ideas" do not lift this gate: show the
  plan anyway, short if the owner is in a hurry. Why: the plan is where the owner catches
  a wrong stage, a duplicate item or a doc that is stale, and a written item looks decided.
- Apply only what the owner approved. Answers that change the plan get a revised plan,
  not a guess. An approval does not answer a question; leave out what depends on an
  unanswered question and list it as still open.
- Number items only where the project's work-item rules allow it (never in a git worktree),
  even when the owner names the number.
```

## Sources

Discover work only from the project's own docs, located through the "Where things go" table in `.bc-agent/AGENTS.md`: requirements (PRD), the decisions folder (decision log and ADRs), research, and the ideas file. Add open GitHub issues (`gh issue list --state open`) when the project uses them (items have `Issue:` lines, or the work-item rules mention issues).

Not sources for new work: code TODOs, session notes, logs, or git history. Why: they record what someone thought once, not what the project decided. `git log` is allowed only to check existing items (has this item's work already landed? when was it last touched?).

A project without the table is not ready for this skill: say so and stop.

## Stages

Count work-shelved as existing work for matching docs, numbering, links and unresolved blockers, not as drafts or gaps to fill. Report conflicts without changing those items. Sync approval does not authorize shelf moves: follow the project's separate owner and move checks in `.bc-agent/AGENTS.md`. Why: a second draft would silently reopen work the owner set aside.

The project lists its stages in order on a `Stages:` line in `.bc-agent/AGENTS.md`; without one, the stages are `now, next, later, unscheduled`, and the plan proposes adding the line. Every open item (in work-shelved, work-drafts, work-ready or work-active) has a `Stage:` line directly under `Done when:` naming one of them. Every open item also has a `Blocked by:` line naming the items it waits for, or `nothing`. `python3 .bc-agent/scripts/work_index.py --check` reports a missing or unknown stage, a missing `Blocked by:` line, and blockers naming unknown, dropped or the item itself, or forming a cycle, and, in the owner's optional ranking `work/order.md`, unknown or repeated names, unshelved open items it leaves out or lists on the wrong side of the ready/drafts tier boundary (the message says where each goes) and items listed above one they wait on; run it while reading.

## When docs and items disagree

- **Docs win.** An item that contradicts the docs is proposed for fixing, not the docs.
- **Docs that disagree with each other are a question for the owner.** When the requirements doc looks stale against a newer decision-log entry, list both (file, section or decision number, date) as a question; do not pick one.
- **Never edit the decision log.** It is append-only; a correction is a new entry the owner writes or approves, and this skill only proposes it.

## What the plan covers

Look for each of these. Before drafting the plan, read [PLAN.md](PLAN.md) for its format.

1. Planned work in the docs with no item: a new item, with its proposed stage and the doc it comes from.
2. Items whose steps are all checked but which are not in work-done.
3. Active items untouched by any commit for a long time (`git log -1 --format=%cs -- <item>`; say what "long" was, default 60 days).
   Also report stale `Held by:` lines: a line on an item no commit has touched for a day (say what "a day" was, from `git log -1 --format=%cI -- <item>`; `work_index.py --json` gives each line's own age as `held_by.age_seconds`), a line naming a session the session tool shows as ended (if none is available, report session status as unverified), a line `--check` calls malformed, and any line left in work-done or work-dropped. Propose removing each; never remove a line from a session that may still be live. Why: a line left behind by a crashed or finished agent shows your dashboard work that is not happening.
4. Draft or ready items whose work already landed in commits: name the commits.
5. Ideas review: give every idea line one proposed verdict (Promote, Already done, Stale, Keep). Already done and Stale need named evidence; without it Keep, with a question if needed. The owner may change any verdict. Approved Promote lines go to `bc-idea-to-draft`, which files them as drafts in the shape of its § What a draft holds.
6. Open items with no or an unknown `Stage:` line, and a missing `Stages:` line.
7. Open items with no `Blocked by:` line, and `Blocked by:` names that are unknown, dropped (in work-dropped), the item itself or part of a cycle: for local names propose the real blockers, or a changed plan for a dropped one. A project whose items have no `Blocked by:` lines at all needs the "Blocked by" note in bc-setup-project's `MIGRATIONS.md`; propose it (not installed: propose installing the Agent Concepts `bc-setup-project` pack first).
   For qualified names use the project's live blocker check (`python3 .bc-agent/scripts/work_index.py --json --no-history`) at audit and again after approved changes. Report each outstanding target, path, reason and next action, even with empty local waits or active work. Missing support, mismatched records or incomplete evidence means upgrade or investigate, never remove the declaration. Leave upstream untouched. Why: static checks cannot see a reopened producer.
8. Links to items by path in docs or other items: docs refer to items by number ("work item 012"); only the generated `work/README.md` links paths.
9. Questions for the owner, each with numbered options and the recommended one first.

## After the owner approves

Before launching the fresh reviewer in step 4, load `bc-durable-subagents`. Else: create a run folder that survives a reboot, write `manifest.md` there (key → artifact path → reviewer → model + thinking → task), state the folder path in chat, and reserve a distinct report path for the reviewer; quote run-wide owner instructions in `## Owner instructions` (`none given` if empty), copy to packets, keep one open pointer to reread before waiting; never delegate data destruction, out-of-policy publishing or breaking quoted restrictions. Request the complete final review as specified in step 4. The parent saves it on receipt; disable any binding that would direct the reviewer to write.

The fallback does not change the owner-approval gate.

If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

1. Write items from `.bc-agent/templates/work-item.md` under the project's work-item rules in `.bc-agent/AGENTS.md`. Number new items as those rules say. Link to the docs an item comes from instead of copying their content. Set a `Kind:` line when the doc makes the kind clear (a bug, a security fix, a feature, ...).
   Apply approved idea verdicts as [PLAN.md](PLAN.md#applying-the-ideas-review) says. Approved Promote lines go to `bc-idea-to-draft` as PLAN.md says; do not plan them. Keep untouched lines and update `Last reviewed:` after applying the verdicts.
2. Run `python3 .bc-agent/scripts/work_index.py --place` for the new items, regenerate with `python3 .bc-agent/scripts/work_index.py`, then run `python3 .bc-agent/scripts/work_index.py --check` and the project's own lint.
3. Commit only your own changes, with a subject naming the sync.
4. Get an independent review of the diff (a fresh reviewer subagent, or the owner when none is available). Give either reviewer the diff, approved plan and answers, relevant sources, project rules and check results. Ask for mismatches with the approvals, lost or duplicated work and item, link or index errors, with locations and evidence, or explicit clearance. Apply the fixes, re-run step 2 and commit them.
5. Publishing: run the publish policy check for this repo, its remote and the current branch, if the machine has one; the overlay named at the top of this skill names it, so read that file now if you have not. Then check the matched rule's `when:` conditions yourself. List the commits the push would send (`git log @{u}..`); if any is not from this sync and the owner has not approved sending it, do not push: name it and ask. If there is no matching rule, or the check is not available, ask. Do not restate the policy.

<!-- copy-of: bc-finishing-development-branch#4-execute-safely -->
Before a push, including one for a PR, run `git remote get-url --push --all <remote>`. If the permission does not cover every address it prints, push nothing through that remote; name the extra one and ask. Push with `git push --no-follow-tags <remote> HEAD:refs/heads/<branch>`; add a tag or another branch only if the permission names it. Why: Git settings can add addresses, branches or tags to a plain push.

In the close-out, name `/bc-draft-to-ready` as the owner's next command for promoted items (not installed: also tell the user to install the Agent Concepts `bc-draft-to-ready` pack); do not run it.

A project scaffolded before the work index has no `.bc-agent/scripts/work_index.py`: see the "Work index" note in bc-setup-project's `MIGRATIONS.md`, and propose adopting it in the plan rather than doing it unasked (not installed: propose installing the Agent Concepts `bc-setup-project` pack first).
