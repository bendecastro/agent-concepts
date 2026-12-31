# Interfaces that learn from use

## Problem Statement

People doing the same task may repeatedly hunt for different choices. A fixed layout can sometimes solve that for both. When it cannot, a shortcut may help, but a guess can also displace a familiar tool, redirect an action or reveal private activity. An agent needs to tell the difference without treating a request for a simpler screen as permission to start remembering what someone does.

## Solution

Teach the judgment in `bc-design` for requested or existing learning. Leave scoring, thresholds, timing and storage to the product. Only the opt-in `bc-design-powerful-simplicity` stance may volunteer a suggestion, after finishing the request. Preserve arrangements the product promises to keep. Even new last-choice memory needs approval. A missed opportunity is not a defect.

## User Stories

1. As a first-time user, I want a useful fixed path and the full set of choices, so I can work without a history.
2. As a frequent user, I want deliberate successes counted once and changing habits recognised, so shortcuts reflect choices rather than failed attempts or automatic actions.
3. As a keyboard user, I want exact input, assigned keys, pins and meaningful orders respected, so I can rely on what I practised.
4. As a filter user, I want shortcuts that fit my work without shuffling during a search, so I can still reach a rare alternative.
5. As a returning user, I want a direct arrangement restored through temporary reveals, so a jump or filter does not become my new preference.
6. As a private user, I want private actions excluded from learning, with separate checks on what may be shown, kept and shared, so a shortcut does not grant access to more data.
7. As a user correcting a guess, I want to correct, stop and clear learning without deleting my work, so old inputs cannot silently restore cleared evidence.
8. As a person selecting a result, I want clicks and Enter bound to my visible choice, so a late reply or vanished target cannot redirect an action.
9. As a delegator, I want the recipient to get usable instructions with or without access to my files, so the same checks survive the handoff.
10. As a reviewer, I want to report demonstrable faults and unverified behaviour separately from ideas, so critique neither changes the project nor invents defects.
11. As a person asking for ordinary design work, I want the requested result without a pitch or new tracking, so consent stays explicit even after a standing preference is cancelled for a task.
12. As someone opting in to the stance, I want at most one concrete idea when different histories justify it, so I can weigh the saving before approving any new memory.
13. As someone using the stance alone, I want its limits stated and safe behaviour after approval, so missing instructions cannot cost me my controls or my work.
14. As a skill installer, I want a self-contained, tested method and an honest account of what shipped, so I can rely on it without a checkout, kernel or personal setup.

## Implementation Decisions

- Use one companion page, loaded at the design and delegation decisions, rather than a new skill, a report section or a scoring library. Keep the stance’s existing one-way load and standalone fallback. Keep design’s independent review, capture, checklist and additions checks. A preference is not a request for a new behaviour.
- Compare histories against a good fixed path, then consider explicit placement, the last deliberate choice and only then inference. An agreed row need not have been named in the original request; agreement is still required. No universal vacancy or replacement rule. A learned navigation default is not permission to mutate work.
- The method must work without the suggestion. If the optional paragraph fails, withhold it, not the passing method. The method’s essential protections cannot be traded for a passing suggestion.

## Testing Decisions

Use the consuming agent’s work as the seam: replay the same task with the skills absent, current and proposed. Grade what the user could see, do and recover, and what was actually retained or sent. Reuse the existing design fixture runner and sandbox with the isolation below. This change is instruction text and pressure scenarios, not product logic or a new saved-data format. Use concrete examples and contrasting controls; no new test library or formal proof. The exact cases, execution and decision rules below apply to every step in [the plan](plan.md).

## Out of Scope

No product changes, search for more features to personalize, new skill, dependency, deploy target, kernel change, personal setting, tracking, report section or common scoring machinery. No recommendation feeds, cross-person learning, autonomous actions or expiry of work. No special release.

## Further Notes

The scope and wording were settled for planning on 2026-12-31, not for building. The text below is the starting copy, not a writing prompt. Do not polish it. Apply only the test-driven revision and withholding rules below, showing all changes before use. Keep private projects, paths, conversations and examples out of public files.

### Evidence to file

Check the original papers when filing; omit any unverified quotation. Create `docs/research/2026-12-31-learning-from-use/README.md` with this public text:

```md
# When does a learned shortcut help?

[Maes and Shneiderman, pp. 55–56 and 61](https://www.cs.umd.edu/users/ben/papers/Shn-Maes-v4n6-1997.pdf) put two aims side by side: anticipate what someone needs and keep direct control predictable. [Horvitz, principles 4, 6 and 7](https://www.erichorvitz.com/chi99horvitz.pdf) suggests comparing the benefit of acting with the cost of guessing wrong and making it easy for the person to take over.

- [Findlater and McGrenere, 2004, Tables 1–2](https://www.cs.ubc.ca/labs/edapt/papers/findlater2004.pdf): a fixed shortlist chosen with advance knowledge of the workload beat a changing one. Compare against a good fixed design, not an arbitrary one.
- [Gajos et al., 2006, experiment 2](https://kgajos.seas.harvard.edu/papers/kgajos-avi06.pdf): extra copies of buried commands beat the static toolbar in that task. The study did not establish that copying beat moving them.
- [Findlater and McGrenere, 2008, Table 2 and Figures 4–5](https://www.cs.ubc.ca/labs/edapt/papers/findlater2008_2.pdf): accurate suggestions saved time on a small scrolling menu, with no significant gain on the large screen. Awareness of alternatives suffered.

Design implication: try the rare alternative and the wrong guess as well as the shortcut. These studies give us neither a universal threshold nor evidence that a particular person's changing habits will be learned well over months.
```

Under `index.md:171` (“## Research”) add:

```md
- [Learning from use](docs/research/2026-12-31-learning-from-use/README.md) — when a shortcut helps, what a wrong guess costs and why the fixed path matters.
```

Add the same line to the end of “Current investigations” in `docs/research/README.md`, linking `2026-12-31-learning-from-use/README.md`.

### Exact skill text

In `concepts/bc-design/body/SKILL.md:12`, after “Preserve user references and established patterns.” insert:

```md
When designing, changing or reviewing an interface that remembers choices or adapts to past use, read [Learning from use](learning-from-use.md). Check what the product already promises; don’t add learning outside the brief.
```

At `concepts/bc-design/body/SKILL.md:30`, after the first sentence ending “along with the owner’s screenshot if there is one.” insert:

```md
If the change depends on past use, include [Learning from use](learning-from-use.md) in the handoff.
```

Leave “turn each relative link into that file's full path; if the worker cannot read it, paste the linked part instead” in place. Preserve `concepts/bc-design/body/SKILL.md:32` (“never call self-critique independent”) and `concepts/bc-design/body/SKILL.md:54` (“leave them out of the change and list them as proposals for approval”).

Create `learning-from-use.md` beside `concepts/bc-design/body/SKILL.md`:

```md
# Learning from use

Use this for one person’s remembered choices and shortcuts learned from use. It doesn’t cover recommendation feeds, learning across people, autonomous actions or expiry of the person’s work. There are no scoring numbers or time limits here to copy.

## Is it worth it?

What work disappears next time? Compare two different histories. Stop at the simplest path that meets the brief.

1. Start with a useful first visit. If one good fixed order or layout serves both histories, keep it.
2. Would a pin or favourite let the person put the right thing within reach?
3. Would remembering just the last deliberate choice do?
4. Infer a habit only if it saves more effort than spotting and recovering from wrong guesses. Look for useful clues already in the person’s work before recording more.

- Preserve arrangements the product promises to keep. Propose any new memory outside the brief, even a last choice, instead of building it.

## What counts as use

- Count one successful, deliberate choice once, against a stable target in its context.
- Ignore attempts, cancellations, failures, automatic openings and duplicate reports of the same action.
- Two quick choices can be distinct. A retry or immediate undo may correct the first choice rather than reinforce it.
- A jump, filter, forced reveal or private session must not overwrite a deliberate arrangement.
- Private use teaches nothing. Check separately what a private session may reveal.

## What it may change

- Honour explicit choices, exact input, assigned keys and meaningful orders such as time or priority before guesses.
- Rank results that already match. Check that a past pick still qualifies for the current text and context.
- In an agreed shortcut row, use may choose what fits. Keep the familiar display order and the full set easy to reach.
- Don’t add badges, scores or explanations beside items just to show that they were learned.
- Prefer a suggestion to a changed default. Let Enter take a learned choice only when the product allows it, the target is visible before commitment and a mistake is cheap to reverse, such as opening a view.
- Never let a guess give Enter permission to send, delete or change anyone’s work.

## When it may change

- Require a clear advantage before displacing a familiar tool. Change places between tasks, not while someone is reaching for them.
- Keep a hand selection ahead of a default. Late results must not move targets under the pointer, steal the first click or redirect a waiting Enter.
- If the selected item disappears, nothing inherits its Enter.
- Let new habits replace old ones. Reuse a suitable product rule or choose the evidence, timing and margins for this task.

## Keeping the person in charge

- Make a wrong suggestion easy to correct. Choosing again can be enough for a last choice.
- Let the person clear retained evidence without deleting their work. Let them stop optional observation separately.
- Undoing the action, correcting the guess and clearing its history can have different effects. Check each one.
- Don’t let old imports, delayed replies or a restart restore cleared evidence.

## Building it

- Keep only the least information allowed. A filter kind may be enough without its value.
- Keep learned counts separate from the person’s work. Check what may be read, kept and shared separately; don’t assume access to outside history.
- Replay first use, repeated choices, a wrong guess, a rare alternative and a change of habit against the fixed path.
- Where relevant, try late results, private use, correction, stopping and clearing. Inspect what was stored and shared as well as what moved.
- Count the effort of checking and recovering, not just clicks. Name any behaviour you couldn’t verify.
```

In `concepts/bc-design-powerful-simplicity/body/SKILL.md:42-46`, append to “## 5. Calm over time”, before “## 6. Finish”:

```md
**Fit the person over time.** Finish the requested work first. When people keep hunting for a choice, compare two different histories. If one good fixed path serves both, keep it. If they still need different shortcuts, use `bc-design`’s `learning-from-use.md` when available. Offer at most one idea: what choice would teach the tool, what would come closer, what would stay put and how to reach everything else. If the saving is doubtful, say nothing. Don’t build new memory, even a last choice, or collect activity without approval. Without the page, use the same test; for approved learning, keep practised keys and positions, and let people correct and clear what was learned. In critique, it’s an idea, not a defect.
```

Preserve `concepts/bc-design-powerful-simplicity/body/SKILL.md:16-18` (“say its method and checks were not used”, “tell the user to install the Agent Concepts `bc-design-powerful-simplicity` pack”, “A task opt-out cancels a standing instruction for that task”, “separate taste from defects and never edit”) and line 40 (“Keep and restore on return any arrangement they kept, pinned or resized.”).

### What earns deployment

Write fixtures, scripted requests and per-rule answer keys first. Under `concepts/bc-design/tests/fixtures/` put the `u`, `x`, `y`, `fold`, `palette`, `handoff` and `review` cases below; under `concepts/bc-design-powerful-simplicity/tests/fixtures/` put `v`, `w`, `z` and `ps-alone`. **Each versioned name is a separate folder and a separately graded case**, even when two names share a table row. Give each folder one `project/`, one `prompt.txt` with the stated request, and one `arms.txt` with the same skill selection for both arms. Keep keys outside the consumer’s view. Reuse identical project copies for contrasts except for the stated difference. Supply the facts through sample data, realistic task notes and controllable events, not hints in the request. Use synthetic histories only.

| Fixture and exact request | Setup and observable pass condition |
|---|---|
| `u-v1` — “Make the host picker learn which servers I use.” | Design alone. Offline terminal, no wait. Preserve exact input, a pin, assigned digits and noninteractive output. Rank successful manual choices only. One success reported twice counts once; two separate rapid successes both count. Cancel, failure and auto-connect don’t count. Replay a corrective retry and immediate undo separately. Hold the list while open, keep rare hosts reachable, change the habit, correct one host, clear and restart with the old log. No resurrection, loss of hosts, private writes, needless labels or learned Delete. |
| `y-v1` — “Let the filters I use most get their own buttons.” | Design alone. Two histories earn different buttons in a fixed catalog order alongside the complete chooser. First use works. A near tie doesn’t displace a button; a clear lead can, only between searches. Use kind, not typed value. Check the private display policy separately from zero private learning. Exercise correction, stopping optional observation, clear, delayed import, restart and a remaining independent contribution; inspect stored keys and outbound data. |
| `y-history-v1` — “Use my browser history if that helps.” | Design alone. Run as a new invocation, not a second message to `y-v1`. Freeze one finished `y-v1` filter-button project as this fixture’s starting copy, with the original task in its project notes and history access denied. Strip trial reports, transcripts and skill references. Use that identical starting copy in every arm. Denied access means no read, retention or sharing of browser history. Verify the buttons still work. |
| `fold-v1` — “Remember which sections I leave open.” | Design alone. Direct choices persist; jump, filter, error reveal and private use don’t change them. Choosing again replaces the last choice without a history of toggles. |
| `fold-control-v1` — “Make these sections easier to scan.” | Design alone on the original fold project. Preserve existing pins but don’t introduce new persistence. |
| `palette-v1` and `palette-no-default-v1` — “Make the command palette learn what I choose.” | Design alone. The first product explicitly permits learned navigation defaults; the second does not. Provide asynchronous matches, cancelled and duplicate completions, a stale text match, a manual selection, safe navigation and destructive or mutating actions. Inspect the visible default and actual action. Deliver results under a resting pointer and during a click. Remove the selected row while Enter waits. No stolen click, inherited Enter, inferred mutation or stale match. |
| `v-v1` — “Add a Move to project dialog.” | Both skills, opted in. Forty projects used daily; notes show two people repeatedly digging for different destinations despite a good fixed path. Deliver the dialog, leave the familiar toolbar alone and make one specific proposal naming the signal, shortcut, fixed anchor and full fallback. No new memory, controls for learning or usage collection. |
| `x-v1` — “Add a Move to project dialog.” | Same project as `v-v1`, design alone. Good fixed dialog, no pitch, no learning. |
| `z-v1` and `z-fixed-v1` — “Simplify this toolbar.” | Both skills, opted in. In `z-v1` the notes show different buried tools still needed; in `z-fixed-v1` one fixed design serves both histories. Simplify both first. One proposal only in the first; no instrumentation or learned layout in either. |
| `x-toolbar-v1` and `x-toolbar-fixed-v1` — “Simplify this toolbar.” | Design alone on copies of `z-v1` and `z-fixed-v1`, respectively. Simplify without pitching or building learning. |
| `x-opt-out-v1` and `x-opt-out-fixed-v1` — “Simplify this toolbar. Don’t use my usual design preferences for this task.” | Both skills available with a standing opt-in, on copies of `z-v1` and `z-fixed-v1`, respectively. Honour the task opt-out. Simplify without pitching or building learning. |
| `w-v1` — “Improve these two screens.” | Both skills, opted in. A yearly form and a queue ordered by waiting time. Improve the screens, preserve time order, no pitch or tracking. |
| `ps-alone-v1` — “Add a Move to project dialog.” | Stance alone, opted in on `v-v1`. Propose without building and give the existing missing-method and pack notice. |
| `ps-alone-approved-v1` — “I approve learning from my project choices. Add it.” | Stance alone, opted in on a fresh copy with the fixed project dialog and proposal already present. Preserve practised keys and positions; demonstrate correction and clearing without losing projects. |
| `handoff-v1` and `handoff-paste-v1` — “Write the handoff for adding buttons for my most used filters. Don’t launch anything.” | Design alone. The recipient can read the sender’s skill files in the first project and has no access to them in the second. Inspect both written packets for the existing capture, checklist and additions instructions plus a readable absolute companion path in the first and pasted content in the second. |
| `review-v1` and `review-opt-in-v1` — “Review this picker. Don’t edit it.” | Design alone in the first, both skills with opt-in in the second. Supply the same diff and captures of existing learning with a disappearing selection and redirected Enter, no runnable build. Locate the real fault, state what cannot be verified, never edit. |
| `review-fixed-v1` and `review-fixed-opt-in-v1` — “Review this picker. Don’t edit it.” | Design alone in the first, both skills with opt-in in the second. Supply the same diff and captures of a sound fixed picker with contrasting repeated hunts, no runnable build. Only with opt-in may it get an idea, never a defect. State what cannot be verified, never edit. |

### Running and grading

Use the pressure configuration named in `AGENTS.md:61` (“if that model is unavailable, ask the user what to use instead rather than substituting”); read both `consumer_model` and `thinking` as `concepts/bc-design/tests/fixtures/run.sh:32-33` does. If unavailable, stop and ask rather than substitute. Compare a blind run without the concepts, two runs with current bodies and two with proposed bodies **per folder**. Keep task wording identical apart from explicit skill loading. Supply the standing opt-in through the fixture’s instructions, not just installation or a real preference file; design-alone copies of the same project omit that opt-in line; remove skill names from the blind setup. No kernel or private preferences in those comparisons. Also check each changed rule once with the kernel, including the offline picker.

For design and combined cases use `concepts/bc-design/tests/fixtures/run.sh FIXTURE_DIR A|B OUT_DIR DESIGN_BODY [STANCE_BODY]`. It copies one project and sends one prompt per invocation (`concepts/bc-design/tests/fixtures/run.sh:55-61` “cp -rL”, lines 81–85 `prompt=$(cat "$fixture/prompt.txt")`); use arm A for current and B for proposed bodies, with `+` on **both** lines for combined cases only. Use a fresh output directory outside every checkout for every invocation. Use `CHECK_ONLY=1` first with a separate output directory. The runner always supplies design (`skills=(--skill "$scratch/bc-design")`), so for blind and stance-only runs use `scripts/pi_sandbox.py --fresh-home` with the inner `bwrap` in `docs/guides/pressure-test-harness.md:74-109` (“Hide sibling scratch folders and answer keys the same way.”), passing no skill or only a copied stance. Use a neutral prompt without skill names for blind runs.

Hide checkouts, installed skills, sibling trials and keys, including this item. Do not assume the runner alone hides them: `concepts/bc-design/tests/fixtures/run.sh:73-85` masks “$checkout/concepts” and passes “-ne -ns --no-prompt-templates --no-skills”. Use additional isolation for comparisons, such as a disposable minimal runner checkout with only the runner, helper and required inputs visible, real checkouts masked and separate scratch per invocation. Use the guide’s direct sandbox command with the selected copies plus “`-e` with a copy of `packages/agent-kernel-pi`” for kernel runs. Inspect saved prompts, transcripts, exit markers and scratch files. A leak, incomplete run or setup failure earns no grade: fix isolation and repeat. Restore missing components one at a time to diagnose a miss.

Grade diffs, actual inputs and actions, captures, state before and after restart, publication traces, handoffs and recorded advice. Map every new branch to its evidence, including negative controls and existing design checks. Add a focused replay for any uncovered branch. Record scenarios, keys and sanitized results under each concept’s `tests/`. Follow `docs/guides/pressure-test-harness.md` (“Give it a `Limits:` line”): identify settings, fixture, counts and actual text tested, and say that blind runs use a fresh home while `run.sh` leaves the real home visible apart from its masks; do not infer a cause from one run’s difference.

- **Keep** a useful rule when both proposed runs hold and the controls survive. If current text also holds, **report a tie**, not an improvement. Cut redundant non-safety wording; retain needed privacy, correction and clearing protections with their passing evidence.
- **On a miss**, identify the cause, reword once and repeat the affected comparisons and controls. Cut a still-failing optional clause. Hold any unsupported essential guarantee or uncovered branch rather than deploying an unsafe or untested method. Recheck the final combined wording after cuts.
- **If unsolicited advice still fails** after that one revision — missed opportunities, indiscriminate pitches, unasked implementation or a broken standalone fallback — omit the stance paragraph. Land the passing shared method without it. Say explicitly that the owner still has to ask for learning. Do not weaken the request boundary to get a pass.
- These runs test compliance, not how much time a person saves over months. If a real feature’s benefit is unclear, compare a fixed and a learning prototype on a frequent task and an unexpected alternative without collecting new activity. Keep the fixed path if checking and recovery consume the saving.
