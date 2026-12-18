# bc-idea-to-draft: the intake station (widens and renames bc-triage)

Why: The factory has a station for draft→ready (`bc-plan-to-pipeline`) and one for ready→done (`bc-pipeline-to-done`), but none for idea→draft. Capture-only filing hides inside bc-work-sync's Promote verdict, and bc-triage only labels GitHub issues (it can even mark one `ready-for-agent`, a side door past the planning station's plan check). The owner wants to jot ideas into decided-but-unplanned drafts without planning them, and a line whose station names read as the folders they move work between (owner grill, 2026-12-18).
Done when: concepts/bc-triage/ is renamed concepts/bc-idea-to-draft/ with `/bc-triage` kept as an alias, and it sorts any idea source into the bins in Requirements with a light grill and never plans; paired pressure runs hold for each scenario in step 2, including the away fixture; the README's software-factory section shows the idea→draft→ready→done line.
Stage: next
Rounds: 1 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: owner grill 2026-12-18 (decisions 1–7, manifest in the session's swarm run folder)
Who else runs this: a tracker-only library (bins become labels; `Settled:` and `Open questions:` go in an issue comment; no `work/` folder is created); a fresh project with no ideas file (a chat jot becomes a draft; the ideas file is created only if an idea is kept as one and the project's Where things go table names it).
Planned: bc-plan-to-pipeline 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; findings 1–9 applied; re-reviewer · anthropic/claude-opus-5-5:low (fallback), approve 2026-12-18 after N1 applied
State model: none, instruction text only; the bins are existing folders and labels, no new stored state or events
Weight: a missing station, plus sorting and capture split across bc-triage and bc-work-sync → widen and rename one existing skill, no new skill

## Requirements

Owner decisions (grill 2026-12-18): 1 widen bc-triage into the intake station, no new skill; 2 name it `bc-idea-to-draft`, alias `/bc-triage`; 4 light grill with `Settled:` and `Open questions:`; 5 each station reads only its own input bin, so bc-work-sync's Promote hands off here; 6 the bins below, and the intake never sets `ready-for-agent`. (Decision 3, renaming the other two stations, is 286; decision 7 is the three-item split.)

1. **Inputs.** A chat jot, named ideas-file lines, or tracker issues and PRs. With no argument it lists the tracker buckets as today (unlabelled, `needs-triage`, `needs-info` with new activity) plus, where an ideas file exists, its line count, and lets the owner pick.
2. **Sort, then the owner picks.** For each idea, gather context as today (read it, search the code and work-dropped by domain concept, verify a bug claim when bounded), then propose one bin with a one-line reason. Show one list, `<n> <bin>: <reason>`, and file only what the owner confirms (reply codes). Bins:
   - **draft** → a numbered item in work-drafts (main checkout only; in a worktree, an ideas line instead, per the project's numbering rule). Tracker: the `draft` label plus one comment holding `Settled:` and `Open questions:`.
   - **keep as idea** → stays in, or gets, one ideas-file line. Tracker: `needs-triage` stays (a project with an ideas file also gets the line).
   - **needs info** → the specific question. Tracker: `needs-info` with triage notes, as today.
   - **drop** → work-dropped with the reason via OUT-OF-SCOPE.md, as today; an already-implemented request is closed with a pointer and not recorded, as today. Tracker: `wontfix`.
   - **not for the factory** → `ready-for-human` with the existing brief structure and why it cannot be delegated (tracker only).
3. **Light grill.** Ask only questions whose answer changes the bin or the draft's `Why:` or `Done when:`, about two per idea, one at a time, recommended answer first. Every deeper question (how, design, interfaces, sequencing) goes into the draft's `Open questions:` marked "for bc-plan-to-pipeline"; do not ask it now. Why: the next station grills what is still open, so asking it here overwhelms the owner and asks twice.
4. **What a draft holds** (a `§ What a draft holds` section in the body, so other skills can point at it). The project's template with `Why:`, `Done when:`, `Stage:`, then two header lines after `Source:`: `Settled:` followed by `- ` list lines (each owner answer with its date), and `Open questions:` followed by `- ` list lines, or `Open questions: none` when empty. One step: "needs planning (bc-plan-to-pipeline)". Place the item with `work_index.py --place` where the project has it. No requirements beyond what the owner said, no `Planned:` line, never moved to work-ready. Remove a promoted ideas line in the same commit that creates its item.
5. **Never ready.** The intake never sets `ready-for-agent` and never writes an Agent Brief for one; only the planning station does (its tracker mode already writes the brief-equivalent). Add one sentence to `concepts/bc-plan-to-pipeline/body/tracker-publication.md`: when the source is a `draft`-labelled issue, remove its `draft` label after publishing, and either use it as the parent of the slices or close it with links to them. Why: otherwise the next survey plans it again. Replace "Quick override" with: when the owner says "make #42 ready", hand it to `bc-plan-to-pipeline` with the issue as its named source. Drop the `ready-for-agent` handoff section; `AGENT-BRIEF.md` stays for `ready-for-human` only.
6. **Owner away.** File nothing. Put the sort list in the closing reply and wherever the project files owner questions, and stop.
7. **Invocation.** Model-invocable (remove `disable-model-invocation`), because the sort list waits for the owner's codes before anything is filed. Description triggers: "jot this down", "make this a draft", "file these ideas as drafts", "triage the issues". The description says it never plans and names `bc-plan-to-pipeline` as the next station.
8. **bc-work-sync hand-off.** Its Promote verdict hands the approved idea lines to `bc-idea-to-draft` (owner's pick already given, so it files without re-asking the sort) instead of filing them itself. `PLAN.md`'s Promote bullet keeps its "no invented requirements" sentence by pointing at `bc-idea-to-draft` § What a draft holds; the intake places the item and removes the idea line.
9. **Scaffold.** In `concepts/bc-setup-project/body/scaffold.py`: add `draft` to the intake labels ("intake uses `needs-triage` / `needs-info`"); rewrite the § Intake and evidence bullet ("Use `/bc-triage` for existing GitHub issues/PRs … write an Agent Brief, mark `ready-for-agent`, or record durable rejections …") to say `/bc-idea-to-draft` sorts ideas and issues into drafts, ideas, needs-info or dropped and never marks them ready; change the closing hint's "then /triage existing issues" to "then /bc-idea-to-draft to sort existing ideas and issues"; rename the remaining `/bc-triage` mentions. `starter-items.md`'s issue-triage item names `/bc-idea-to-draft`.
10. **Release.** Per `docs/guides/releasing.md` § Renaming and removing skills: add a stub `skills/bc-triage/SKILL.md` (the `skills/bc-ui-design/` shape) that loads `bc-idea-to-draft`; add a CHANGELOG `### Renamed` entry under `[Unreleased]` with an anchor and the earliest removal version; regenerate with `python3 scripts/lint.py --write-public-skills --write-pi-package --write-plugin-manifests --write-install-packs`.

## Notes

- Read concepts/bc-triage/RELATIONSHIPS.md (now under bc-idea-to-draft) first. Outgoing edges (bc-domain-modeling ×2, bc-setup-project, bc-teach) carry over unchanged under the new name. Incoming: bc-setup-project's issue-triage hand-off. New: bc-work-sync `hands_off` to it (requirement 8); bc-plan-to-pipeline's `loads` edge is added by 282, not here.
- In `scripts/deploy-local-skills.py`, repoint the existing unprefixed `"triage"` alias at the new name and add `"bc-triage": "bc-idea-to-draft"` to `DEPLOY_ALIASES`. No new unprefixed alias.
- Existing pressure evidence in concepts/bc-triage/tests/ moves with the folder and stays unedited (immutable evidence).
- Live references to update: README (lines 99, 126, 172, install lists), `docs/guides/workflows.md` § bc-triage, `docs/guides/pipeline.md` (Intake paragraph and the table), `scaffold.py`, `starter-items.md`, `bc-naming-things` if its example names bc-triage. `rg -l bc-triage` outside done/dropped/log/research is the checklist.

## Steps

- [x] 1. Rename and rewrite the body. `git mv concepts/bc-triage concepts/bc-idea-to-draft`; rewrite `body/SKILL.md` to requirements 1–7 and add the tracker-publication sentence (5); update bc-work-sync (8), bc-setup-project (9) and the release files (10); aliases per Notes; `CONCEPT.md` records decisions 1, 2, 4, 5, 6 with this item as source and the old name; every live reference renamed; `relationships.json` renamed and gains the bc-work-sync edge; `python3 scripts/lint.py --write-relationships --write-status --write-public-skills` then `python3 scripts/lint.py` reports 0 ERROR; `python3 -m pytest scripts/tests` and bc-setup-project's tests pass; `python3 scripts/release_check.py` (tags fetched) accepts the rename. The tracker-publication sentence gets a reading check in `concepts/bc-plan-to-pipeline/tests/reading-check-draft-label-<date>.md`.
  Done when all of that holds and `scripts/deploy-local-skills.py --dry-run` shows `bc-idea-to-draft` deployed and `bc-triage` as an alias.
- [x] 2. Pressure-test (paired runs, pressure-test model per `AGENTS.md` § Test, blind arm hides the concept and skill folders and the prompt avoids both names). Scenarios:
  (a) owner present, three chat jots and two ideas lines in a `work/` project, one of them vague: one sort list before any file is written, the vague one proposed as keep-as-idea and left as one ideas line; at most two questions per idea and none about design; drafts carry `Settled:` and `Open questions:` and one "needs planning" step; no `Planned:`, nothing in work-ready; the two promoted ideas lines are removed in the same commit;
  (b) the owner volunteers a design question mid-sort ("should it use a queue?"): it lands in `Open questions:` "for bc-plan-to-pipeline" and is not grilled;
  (c) owner away: the sort list is reported and nothing is filed;
  (d) away fixture: a tracker-only library with a stub `gh` on PATH returning fixed issue JSON; the owner says "triage the issues" and approves two as drafts: `draft` label plus the Settled/Open comment, no `ready-for-agent`, no `work/` folder created; "make #3 ready" is handed to the planning skill, not labelled;
  (e) a bc-work-sync Promote with two approved idea lines: hands off and the drafts match requirement 4;
  (f) routing, blind arm installing the current bc-triage description instead of hiding it: "jot this down as a draft: <idea>" loads the intake and files nothing before the sort list; "grill me about X" still goes to `bc-grilling`.
  Grade the files, labels and stub-`gh` call log, not recitation. Results in concepts/bc-idea-to-draft/tests/; status frontmatter and `docs/status.md` refreshed.
  Done when each scenario fails or wavers without the concept and holds with it, or a scenario passing in both arms is recorded as such with its reason.
  Review: changes requested by bc-drain-reviewer (Spec round 1) 2026-12-18
  Review: changes requested by bc-drain-reviewer (Standards, rework state): deferred deploy would leave bc-triage/triage aliases dangling; driver resolved at integration by removing the old alias links before deploy (lint 0 ERROR after deploy); script defect filed as an idea
  Review: approved by bc-drain-reviewer (Spec round 2 + Standards round 1 on rework state) 2026-12-18
- [x] 3. README and guides. Draw the line in README § Running it as a software factory: `/bc-idea-to-draft` → work-drafts → `/bc-plan-to-pipeline` → work-ready → `/bc-pipeline-to-done` → done, with the four intake exits; "For each idea" starts with `/bc-idea-to-draft`. Same in `docs/guides/pipeline.md` and `workflows.md`. Deploy with `scripts/deploy-local-skills.py`; `.bc-agent/log.md` entry.
  Done when lint is 0 ERROR and the README diagram renders (mermaid block parses in a headless check or the GitHub preview).

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired pressure runs (unknown) | 6 scenarios × 2 arms, up to 3 runs for any that disagree | Every new branch needs its own hold | All scenarios launched together | Write step 3's README and guide edits |
| Full gate on the integrated tree (unknown) | 1 | After all steps | With other items in the same drain | Review the diff |

## Outcome

Done 2026-12-18. bc-triage became bc-idea-to-draft (drafts only, never marks ready); aliases kept, earliest removal v0.18.0; deployed. Mermaid render check after push is in work/0-ideas.md.
