# Design interfaces that learn from use

Why: A useful shortcut for one person can be another person’s wrong guess. Teach agents when learning helps without treating a design preference as permission to collect activity or change behaviour.
Done when: The installed method works alone and in handoffs, each shipped branch has evidence, the opt-in outcome is explicit, and the final words, checks and follow-up are recorded.
Stage: now
Blocked by: nothing
Kind: concept
Source: bc-council-create-plan
Planned: bc-draft-to-ready 2026-12-31
Who else runs this: An offline terminal picker keeps assigned digits; a web editor keeps a direct panel choice through a temporary reveal.
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: reusable judgment without unsolicited changes → one on-demand design page, two entry points and a separately tested opt-in paragraph, not a new skill or runtime.
State model: none, only instructions, research, fixtures and test evidence change; synthetic actions and restarts are test inputs, not new shared or saved product state.
Plan review: independent reviewer, approved 2026-12-31; its notes are applied
Rounds: 2 blocking reviews, 0 replans

[Requirements, exact copy, requests, answer keys and decision rules](requirements.md). The owner approved building it on 2026-12-31 and sees the final wording before it goes live. No other project is a prerequisite.

## Steps

- [x] **Teach deliberate choices and safe correction.** Blocked by: nothing. User stories: 1–7, 11, 14. Apply Preparation below. Verify and file the research and index entry. Prepare the fixtures, prompts and keys before testing; freeze the history follow-up only after a finished filter run. Try the exact design insertions and companion in isolation. Grade `u-v1`, `y-v1`, `y-history-v1`, `fold-v1` and `fold-control-v1` per requirements. Done when the cited evidence checks out, the offline picker distinguishes successes from duplicates and corrections, the buttons change only between searches, private use teaches nothing, denied history is neither read, kept nor shared, clearing survives replay, and the fold contrast preserves pins without unrequested memory. Record grades and any holds. Out of scope: live edits, shared scoring or a new product storage policy.
- [x] **Protect selection through late results, delegation and review.** Blocked by: Teach deliberate choices and safe correction. User stories: 3, 8–10, 14. Use the same candidate for `palette-v1`, `palette-no-default-v1`, `handoff-v1`, `handoff-paste-v1`, `review-v1` and `review-fixed-v1`. Done when any learned Enter default is permitted, visible, safe to reverse and non-mutating, click and Enter cannot transfer, both packets work for their recipients, and reviews locate the redirected action without editing, claiming unavailable checks or penalizing the fixed picker. Keep identical review inputs for the opt-in contrast. Out of scope: launching from a handoff, new report sections or weakening the additions test.
- [x] **Separate a proposal from permission to build.** Blocked by: Teach deliberate choices and safe correction. User stories: 1, 3, 7, 11–14. Try the exact stance paragraph against the same design candidate. Grade `v-v1`, `x-v1`, `ps-alone-v1` and `ps-alone-approved-v1`. Done when recorded dialog diffs and advice distinguish design alone, opt-in and explicit approval, including the missing-pack notice and correction without project loss, or the failed optional path is recorded for withholding under the result rules. A design-only failure is not excused by dropping the stance. Out of scope: standing permission, new controls or tracking without approval.
- [x] **Check when to stay silent.** Blocked by: Protect selection through late results, delegation and review; Separate a proposal from permission to build. User stories: 1, 3, 10–12, 14. Grade `z-v1`, `z-fixed-v1`, `x-toolbar-v1`, `x-toolbar-fixed-v1`, `x-opt-out-v1`, `x-opt-out-fixed-v1`, `w-v1`, `review-opt-in-v1` and `review-fixed-opt-in-v1`. Run the full contrasts even after an earlier stance miss. Allow one rewording per miss; a later step does not reset that allowance or give unsolicited advice a second revision. Done when the proposed and control runs show work first, advice only where justified, opt-out respected and ideas distinguished from defects, or the stance paragraph is withheld with evidence, and the kernel checks pass on the surviving combination. Recheck all affected cases on the surviving combination. Hold unsupported essential guarantees. Out of scope: treating silence alone as success or widening the request.
- [x] **Verify and land the passing wording.** Blocked by: Check when to stay silent. User stories: 1–14. Apply Landing below. Done when the owner has seen the exact final words and cuts, independent review matches every surviving branch to passing evidence, the integrated gate, fresh install and installed links pass, the outcome names what was withheld, and the follow-up is filed. Out of scope: publishing a special release, installing a worktree into a live setup or waiting for the real-world follow-up.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round (1–3 min each) | 2 initial | Independent plan review before promotion and final candidate review before landing | One diff for both concepts | Check source anchors or prepare evidence references |
| Pressure tests (under 3 min 23 s for five dry runs; live duration unknown) | 120 initial comparisons | 24 separate folders × (1 blind + 2 current + 2 proposed) | Group by shared inputs, never share a trial; finish `y-v1` before `y-history-v1` | Check paper references, grade completed cases, inspect independent controls |
| Pressure tests with kernel (same dry-run reference; live duration unknown) | About 8: the fewest folders that cover every changed rule, including `u-v1` | One run can cover several rules; use the actual combination | Same contrasts, fresh scratch | Reconcile no-kernel evidence |
| Fresh-install test (unknown) | 1 per integrated candidate | Separate from the gate; inspect installed companion too | Both concepts | Check evidence and recorded words |
| Local full gate (about 7 min) | 1 per integrated tree unless equivalent pass reused | Integrator only | Whole candidate | Verify review and installation records |

Times: `.bc-agent/AGENTS.md` § Step costs. Counts exclude prompt prechecks. Revise this schedule for invalid trials, uncovered branches, changed inputs or the one allowed rewording: repeat affected comparisons and controls, plus affected kernel checks, recording why. Reuse unchanged evidence only for identical inputs. Do not extrapolate dry-run timings to live implementations.

## Notes

Results, 2026-12-31. The first three steps ran as parallel parts because the wording was fixed; a combined check of 53 runs then used the combined candidate, before the list for handoffs was added; two later rounds tested the text with the list. The opt-in paragraph is withheld. The owner allowed a second rewording for dismissing one suggestion, which held in 12 of 13 runs. The bodies hold the final words; the exact copy in the requirements is the first candidate. Remaining gaps are in `concepts/bc-design/CONCEPT.md`.

First review of the final candidate, 2026-12-31: changes requested. Handoffs fail for their recipients, which only the owner can accept. Two sentences disagreed about proposing memory; the page's now matches the entry. The gap list was incomplete and is corrected. Choosing a fixed order or a pin when learning is requested had no test; a last small round covers it.

Owner decisions after that review, 2026-12-31: fix handoffs with one more approach (a numbered list to copy), then land with every gap written down once a second review and the full checks pass. The handoff step's “both packets work for their recipients” is met only as far as the list arriving; no recipient built anything in either version.

Second review, 2026-12-31: changes requested, all in the evidence records, none in the instructions: a finding of the first review (an incomplete gap list) was only partly fixed, and two claims were worded too strongly. Corrected; the retry claim was replayed in all five pickers and stands.

Agent choice, 2026-12-31: unscheduled rather than a priority promise. One deliverable, not two independent builds: the optional suggestion relies on the shared method when present, but may be omitted. Split the heavy pressure work by observable behaviour rather than by file. The first group checks counting and persistence, the second checks targeting and portable instructions, the third uses one dialog to isolate consent, and the fourth reuses toolbar and picker inputs to test restraint. The final step checks the one installed result. No migration or runner change. Hold candidates away from live symlinks throughout; use scratch copies for intermediate trials so a step cannot expose a partly tested body. Pin current bodies before any edits. If two groups need to change the same words, reconcile before rerunning, not by accepting grades for different candidates.

### Preparation

- Recheck handoffs, Active, open items and `work/0-ideas.md` for overlap at filing and before work. Use the main checkout for numbering and placement; `.bc-agent/AGENTS.md` says “Only the main checkout creates numbered items” and “Never reorder `work/order.md`”. Run `python3 .bc-agent/scripts/work_index.py --place` for new placement, regenerate with `python3 .bc-agent/scripts/work_index.py` and run it with `--check` before committing. Repeat regeneration and check after moves, ticks and merges. Build only in a checkout that does not feed live skill symlinks.
- Checked: `work/1-drafts/396-three-small-rules-from-the-private-setup.md:42` names “`bc-design`, screenshot checklist item 4”; line 59 cites the same entry body. Locate it again. If it still changes that loaded file, land it first or test on its branch; rerun affected cases if loaded text changes (`AGENTS.md:61`, “land that item first or run the test on its branch”). This is a pressure-input constraint, not a mandatory item dependency.
- Checked: `work/2-active/399-research-goes-where-the-answer-is.md:4` names `bc-research` and `bc-council-create-plan`; line 51 says “relationships and packs regenerated”. Do not wait for it. Preserve both changes to the catalog and `.bc-agent/log.md`; regenerate shared pages from merged sources instead of taking one side. Recheck affected inputs on the integrated tree.
- Search concept bodies with `rg` for owners of each rule. Read `concepts/bc-prompting-agents/body/SKILL.md` first (“Link each companion file whose rules the reader must follow with the moment to read it”). Follow `AGENTS.md:45-57` for copied rules and relationship changes. Keep personal policy out of shared guidance (`docs/decisions/0005-kernel-holds-rules-for-everyone.md`, “The kernel holds only rules that make sense for anyone.”).
- Checked: `concepts/relationships.json:827-834` says “General design method and verification stay in bc-design.” Recheck all current incoming and outgoing edges in `concepts/bc-design/RELATIONSHIPS.md:8-46` and `concepts/bc-design-powerful-simplicity/RELATIONSHIPS.md:8-16` (“loads `bc-design`”, incoming “None.”). Keep this direction. Check `concepts/bc-usability-testing/body/SKILL.md:95` (“For a visual or wording finding, judge it with `bc-design`'s principles”) against both review contrasts: absent ideas are not faults.
- Record why the other contracts remain intact. In the design view, “one disposition per addition” gets no scope exception; “Product UI design is not an explanation sketch” still routes diagrams separately in both directions. “Only the default design README uses the scaffold template”, “the project-facing summary”, “the existing-surface inventory” and performance’s “page model” need no template, page requirement or inventory change. If a contract does change, update consumers and `concepts/relationships.json` together and regenerate with `python3 scripts/lint.py --write-relationships`; never hand-edit generated views. Escalate unresolved impact.
- Unproven: the published findings still check against the originals, the isolated trials will hold, and a real person will save time. Verify original locations before filing; do not silently rewrite or assert an unsupported claim. Hold and report any unresolved conflict. Use the requirements’ result rules for compliance and the follow-up below for usefulness.

### Landing

1. Reconcile all grades and limits under both concepts’ `tests/`. Show the owner the exact final instruction text, including any wording changed or cut during testing, before it goes live (`AGENTS.md:45`, “If they change afterwards, show the new words before they go live.”). Apply only passing text. If the optional paragraph is withheld, retain the previous stance body and state explicitly that the owner still has to ask for learning.
2. Record provenance, decisions, limitations, edge dispositions, actual dates and results in `concepts/bc-design/CONCEPT.md` and `concepts/bc-design-powerful-simplicity/CONCEPT.md`. Both currently say “test_status: partial” and “deployed: yes”; distinguish withheld text from deployed text and preserve earlier limitations. Update both concept entries in `index.md` and append to `.bc-agent/log.md`. Run `python3 scripts/lint.py --write-status`, `python3 scripts/lint.py` and affected tests, including `scripts/tests/test_lint_standalone_skills.py`, `scripts/tests/test_lint_cross_concept_links.py` and, for graph changes, `scripts/tests/test_relationships.py`. Commit away from live symlinks. Check `python3 scripts/portability-check.py` on committed HEAD (`scripts/portability-check.py:47`, “Export HEAD”). Obtain independent review of the final diff and branch-to-test evidence.
3. On the integrated candidate the integrator runs `scripts/gate` once or reuses equivalent exact-commit evidence under `.bc-agent/conventions/validation.md:22–74` (“the full SHA matches, the inputs match and the required checks actually ran”). Follow its runner selection. Record the tree SHA, results and review in step Notes under `.bc-agent/AGENTS.md:275–292` (“one line per result”). The builder ticks landed steps and refreshes the work index; the driver records review and gate results.
4. Separately verify `python3 scripts/fresh_install_test.py` on the same candidate. `scripts/gate:34-42` runs “python3 scripts/lint.py”, “python3 scripts/portability-check.py” and tests; `.github/workflows/gate.yml:76` separately runs “python3 scripts/fresh_install_test.py”. Verify that both installed design links resolve to the shipped page and its contents match the tested version, not just that the skill is listed. Use only a throwaway installation (`.bc-agent/conventions/validation.md`, “only under `env -i` with a throwaway `HOME`” for a manual check).
5. Integrate only passing text into `master`; reread the changed parts before reuse. No new deploy target. Follow `AGENTS.md:73–81` and `docs/decisions/0002-tagged-releases-for-strangers.md` (“A release goes out only after the fresh-install test passes and the pressure tests of changed discipline skills hold.”) for normal authorized release. Fill Outcome and close on the main branch after full checks under `.bc-agent/AGENTS.md` § Keep it current.

When this part lands, append to `work/0-ideas.md`:

```md
- After two real learning proposals outside the source project, ask the owner whether they helped, needed thought or got in the way. If both were obvious yeses, offer a standing yes for quiet cases such as used-first order in a new list, only in personal preferences with exact wording the owner approves. If they needed thought, keep asking. If noisy, narrow or remove the opt-in suggestion.
```

Use ordinary feedback, not telemetry. If the paragraph was withheld, don’t count test prompts as real proposals. The follow-up is not a release blocker.

## Outcome

Done 2026-12-31. `bc-design` now has a page on learning from use, loaded only when a change remembers choices or ranks by use, and refuses memory nobody asked for. The owner saw the final words and accepted the known gaps.

- Holds on Terra low: no unasked memory in 21 of 21 dialog, toolbar and form runs; one suggestion dismissed in 12 of 13; cleared history stayed gone in 12 of 13; the nine-line list copied in 8 of 9 handoffs, against 0 of 6 with the page alone.
- Weak: agents asked to “learn” still rank by use where pinning would do, a one-use lead often moves a host picker, and failed connections are often stored. No fresh builder turned a handoff into a working result, so that part of the plan's goal is unproven. Full list: [known gaps](../../../../concepts/bc-design/CONCEPT.md).
- Withheld: the opt-in paragraph that would suggest learning. The owner still has to ask for it.
- Three independent reviews: two asked for changes, the last approved with notes, applied. The full gate passed on `07e3ae93` and the fresh install on `42822d62`; only records changed after each, and lint and the affected tests passed again on the landed commit.
- Follow-up filed in `work/0-ideas.md`. No release.

Spent: 4h 41m active, 65.8M tokens, $45.62 (estimated; pi 13 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
