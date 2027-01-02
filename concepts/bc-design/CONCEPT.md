---
test_kind: pressure
test_status: partial # 2027-01-02 matching sizes are measured: reading check only (tests/reading-check-measure-matching-sizes-2027-01-02.md); 2026-12-31 on Terra low: learning from use: dismissing one suggestion 12 of 13, clearing 12 of 13, no unasked memory in all 21 dialog, toolbar and form runs, copied list in 8 of 9 learning handoffs (page alone 0 of 6), fixed order kept when it serves everyone 3 of 3; weak, counted as holds: narrow leads (1 of 7) and discarding failures (2 of 7) in the host picker, pins before guesses 0 of 2 (tests/pressure-learning-combined-2026-12-31.md, tests/pressure-learning-handoff-list-2026-12-31.md, tests/pressure-learning-first-steps-2026-12-31.md); 2026-12-30 on Terra low: First look, six unrelated surfaces: fresh agent asked in 12 of 12 runs (old text 1 of 12), no control broken in 24 (tests/pressure-quiet-has-a-limit-results-2026-12-30.md); 2026-12-25 on Terra low: a redesign starts from the real screen, command line 2 of 2 runs (old text 0 of 1), web shop 2 of 2 runs (old text 0 of 2), both on the final wording (tests/pressure-real-screen.md); 2026-12-21 item 308 on Terra low: required report lines tested and did not hold (a-v2 B 2 of 2 runs, c-v2 B 1 of 2 runs; report lines written in 13 of 13 runs with the changed body); the tested body is not on master, the deployed body is item 304's (tests/pressure-308-results-2026-12-21.md); 2026-12-20 item 304 on Terra low (failing fixtures also Terra high): Added elements while building b 2/2 (A 0/1), mid-batch failure c2 2/2 (A 0/1), ordinary-use c3 2/2 (tie), review-mode Added elements b2 2/2 (tie, gate waived by owner); sticky/confusable/shared-action checks a 0/2 and failure focus c 0/2 at low and high (tests/pressure-universal-and-accretion-results-2026-12-20.md); earlier: 2026-12-10 Terra low passed the ordinary and single-colour critique treatment (../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md); 2026-12-10: existing design home and single-commit seed dry run PASS (tests/pressure-existing-design-home-2026-12-10.md; ../bc-performance-guardrails/tests/pressure-single-commit-seed-results-2026-12-10.md); 2026-12-21 reading check: companion links name their moment (tests/reading-check-companion-moment-2026-12-21.md)
tested: 2027-01-02
deployed: yes
---
# Concept: bc-design

[Standalone audit, 2026-12-26](tests/standalone-handoff-2026-12-26.md) (reading check): Relative links lose their base when the worker receives only a copied brief.

## What it is

- **Prefer the project’s design home (item 222, rigidity and narrowness audit group D).** Seed the scaffold design README only when no home exists; a separate template commit makes setup distinguishable but is not required. The GitLab CLI fixture reused its design conventions. [Pressure results](tests/pressure-existing-design-home-2026-12-10.md).

A cross-surface UI design skill for any visible change, from a single control to a redesign. It starts with task and input needs, established systems and ranked principles, then scales visual critique and capture to the work. Its lean entry points to principles, new work, existing apps and surface-specific capture recipes.

## Design decisions (2026-11-11)

- **Stop critique on evidence rather than a round count (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a fixed round count that can buy redundant captures. Stop when critique locates no material defect; keep baseline for redesigns and post-change capture even for a small change, or explicitly leave the visual claim unverified. Design-home scaffolding, performance’s page-model reuse, usability principles and explanation-diagram routing are unchanged. [Pressure results](../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md).

- **A redesign starts from the real screen (item 344, 2026-12-25).** An agent redrew a status screen from its source code with invented numbers. The owner approved it, and after the build it turned out that they no longer used what it reports on. The baseline is now the running screen with its user's real data, saved even if empty; an empty one prompts the question whether it is still used. Real data brings private data into `captures/`, so such captures stay out of commits. Not adopted: a usage check before every design change, since small changes already need a capture. [Pressure results](tests/pressure-real-screen.md). Edges rechecked: `bc-design-powerful-simplicity` and `bc-usability-testing` load this skill and state no baseline rule. Usability testing's ban on the owner's real data governs its test sessions and stays the stricter rule there.

- **Private overlay (2026-12-10).** The workspace overlay convention lets an owner choose among stated defaults without changing mandatory skill or project rules. The design-page scaffold, UI routing, critique loading and page model shared with performance guardrails are unchanged.

- Replace the previous web-focused concept without an alias. Trigger on any visible user-interface change, not pure explanation diagrams or invisible changes; effort scales with scope.
- Keep one principles-first skill with progressive disclosure. Separate evidence-backed standards from conventions; apply platform metrics only to their domain.
- New work gets a subject-grounded thesis, tokens and anti-attractor critique; landing pages are one case, not the default. Existing applications conform to their theme, components and container behavior, including structured data and states.
- A capture and written per-image checklist critique gate every visible change; small changes need a post-change capture, and redesigns and “looks bad” complaints start from a baseline and iterate until a round finds nothing material. Preserve rounds, inspect originals and 1:1 crops, and report unavailable capture as visually unverified.
- Capture in the actual host when it controls sizing. Screenshots cannot prove behavior, keyboard, focus or semantics; check those separately. Model scores are not acceptance criteria.
- Capture recipes are tool-agnostic, not dependent on unavailable skills. Modern Web Guidance is a web-only lookup: a pinned CLI search with telemetry off, used on demand, not its installed skill, whose trigger fires first on every HTML/CSS/JS task (decided 2026-11-21 by the owner); Material Design is an optional system, not a universal default. Stack and harness remain neutral.
- A dedicated designer may work presentation-only, report behavioral bugs, and hand captures to the orchestrator; redesign review is independent and blind to designer reasoning, with located defects rather than scores.
- Pressure-tested in two rounds on 2026-11-11, without and with the skill on the configured pressure model; results from the previous `frontend-design` contract do not carry over.
- The bc-prompting-agents quick-reference block remains a concise companion; bc-explain-visually hands product UI work here, while explanation diagrams stay with bc-explain-visually.

- Deliberately dropped Linear-specific restraint, a universal hard-rules list and fixed section sequence: host, task and brief govern these choices. Dropped a fixed motion quota because Anthropic recommends one orchestrated motion while OpenAI suggests 2–3; use context and reduced-motion needs instead. Dropped the CSS specificity note as general implementation advice, not a design contract.
- bc-explain-visually’s incoming UI-design handoff remains intact: this change refines capture and design checks without changing its routing.

- 2026-11-11: Require item-by-item critique of the whole captured surface, including unchanged defects; A-with missed the existing select (grade ABC).
- 2026-11-11: Persist the new-work plan and each round’s critique alongside captures as work proceeds; B-with and C-with timed out without written evidence (grade ABC).
- 2026-11-11: Use working-directory capture files with round and state identifiers and unique suffixes; grading found shared external capture locations and overwrite risk (grades ABC, GHI).
- 2026-11-11: Treat a short label or key wrapping despite room as a defect at any break; grading found a word-boundary wrap missed (grade GHI).
- 2026-11-11: Trigger on UI review, acceptance and shipping verdicts as well as changes; grading found review-only requests did not load the skill (grades DEF, GHI).
- 2026-11-11: In non-interactive runs take the recommended option and report the assumption when nobody can answer; grading found headless runs stalled on questions (grade GHI).

- 2026-11-21: Added the `design-framework.md` companion so short-lived agents build consistently across a project: read the project's `docs/design/README.md` (template from `bc-setup-project`), name the reused part before adding or restyling a control, place each rule as prose, shared code/token, lexical check or screenshot review ("could two people disagree?"), ask the owner with numbered pictures in `owner-notes/<item>/`, land the page line with the code, add a project-owned falling-baseline check when a control kind is first named, and capture every surface a changed part reaches. No fixed page list and no shared checker tool (owner decisions). The trigger widens to recording a design decision; the inventory step sits in the companion the skill links, because the drift it fixes happened while adding a control, not while recording a decision. bc-explain-visually's incoming handoff is unaffected: routing of product UI work is unchanged.
- 2026-11-27: Description and opening line widened to name everything a user sees or operates: wording (labels, help text, error and status messages), commands and flags, keyboard and focus, states, accessibility and motion, plus a needed colour/size/control/message pattern the project lacks and recording or checking a design decision. Why: the old description led with UI, layout and styling, so agents could skip the skill for CLI wording, flags, new tokens or design decisions (owner decision 2026-11-27). Relationship edges unaffected: bc-explain-visually's handoff and bc-setup-project's UI-or-CLI handoff keep the same routing; the trigger check is in `tests/trigger-description-results-2026-11-27.md`.
- 2026-11-27: Renamed `bc-ui-design` to `bc-design` (owner decision), so the name matches the widened scope: design is not only UI. The old name stays a deploy alias, like earlier renames, so existing project design pages and muscle memory keep working.
- 2026-11-21: Agents decide taste calls instead of asking: pick the closest fit, define it once as a token or shared part, record it on a design page as the agent's choice, and list it as an FYI. Ask the owner only to contradict a recorded decision or remove something users rely on. Why: the owner's goal is consistency, not sign-off (one place to change beats a thousand); pressure evidence showed a weak model hard-coding hex colours in a component without asking or recording a reusable value.

## Provenance

- Work item `396-three-small-rules-from-the-private-setup` (2027-01-02), from a comparison of the maintainer's private setup with the public skills before a release.
- [Anthropic design skill](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) — subject grounding, thesis and anti-cliché critique.
- [OpenAI design guidance](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4) — archetypes, imagery, utility copy and visual checks.
- [OpenAI frontend cookbook](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_frontend) — stack and multimodal context.
- [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance-src) — web platform pointer.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Nielsen's heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [Norman on signifiers](https://jnd.org/signifiers-not-affordances/), [Fluent layout](https://fluent2.microsoft.design/layout) — accessibility, usability and perceptual principles; individual checks cite their sources.
- [WebGen-Agent](https://arxiv.org/html/2509.22644), [MLLM as UI Judge](https://arxiv.org/html/2510.08783), [ArtifactsBench](https://arxiv.org/html/2507.04952) — visual feedback and judge limitations, not proof of any universal score threshold.
- [Shelfmark brief](../../docs/research/2026-11-10-front-end-design/brief.md), [visual hill-climb handoff](../../docs/research/2026-11-10-front-end-design/theo-ui-hill-climb-handoff.md) — concrete failure modes and capture-loop evidence.
- [Principles research](../../docs/research/2026-11-10-front-end-design/principles-research.md) and [Agent Skills research](../../docs/research/2026-11-10-front-end-design/agent-skills-research.md) — research behind the ranking and trigger.
- A reflection on one extension project's design drift (2026-11-21, owner-reviewed): drift came from choosing a new part, not misreading a rule; its `design-system.test.ts` is the worked check example.
- [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) — group tokens by role and list banned patterns; no Stitch dependency.
- [GOV.UK Design System](https://design-system.service.gov.uk/), [Primer](https://primer.style/), [Carbon](https://carbondesignsystem.com/) — design docs organised as small current-state pages per component or pattern.
- [bc-prompting-agents](../bc-prompting-agents/body/SKILL.md) — instruction altitude and anti-slop block.

- [Learning from use](../../docs/research/2026-12-31-learning-from-use/README.md) — five papers behind `learning-from-use.md`: compare with a good fixed design, count the cost of a wrong guess.

## Tests

[Matching sizes are measured](tests/reading-check-measure-matching-sizes-2027-01-02.md), 2027-01-02: reading check, no model run.

2026-12-21 (item 307): [reading check](tests/reading-check-companion-moment-2026-12-21.md) for the link to `surfaces.md` before choosing sizes or units for a host, or what to capture. Pass; a reading check, not a model run.

[Real screen](tests/pressure-real-screen.md), 2026-12-25: the baseline of a redesign, for a command and a web page.

[Pressure scenarios](tests/scenario.md) cover the new contract. [Results](tests/results/README.md), 2026-11-11: the skill made the difference in A, C, H and I; B and G held with it but lacked a clean baseline; E and F did not discriminate. Known gap: D (extension popup in its real host) failed in both variants, and three edits made after the last round are untested.

Item 304, 2026-12-20 ([results](tests/pressure-universal-and-accretion-results-2026-12-20.md)): Added elements (building) and mid-batch failure hold and beat the old body; ordinary-use review and Added elements in review hold but tie. **Known gaps, at Terra low and high:** sticky-control inspection, confusable-pair judgement, per-layout shared actions (fixture a) and focus on a load failure (fixture c). Deployed as partial by owner choice after the advisor council; follow-up 308 adds required report lines.

Item 308, 2026-12-21 ([results](tests/pressure-308-results-2026-12-21.md)): four required report lines were tested on repaired fixtures a-v2 and c-v2 and **did not hold** (a-v2 B 2/2, c-v2 B 1/2: one B run dropped the row selection). Both c-v2 B runs moved focus to the error, which A did not. The tested body is not on `master`; its patch is in the machine-local run folder.

## Deploy targets

Deployed 2026-11-11 by `scripts/deploy-local-skills.py`: relative symlinks for the shared bus `~/.agents/skills/bc-design`, Pi `~/.pi/agent/skills/bc-design`, and Claude Code `~/.claude/skills/bc-design` (deployed as `bc-ui-design` until the 2026-11-27 rename; `scripts/deploy-local-skills.py` keeps `bc-ui-design` as an alias).

## Design decisions (2026-12-20)

[Item 304 council](../../docs/research/2026-12-20-powerful-simplicity/council-memo.md): intent, preferences, recovery and attention over time matter even without a style request. Judge gaps under alignment (9), since token compliance alone misses awkward groups. Use 22–25 as practitioner checks, not standards. [Scenarios](tests/scenario.md) await paired runs.

- To bc-explain-visually: the description still excludes explanation diagrams.
- From bc-explain-visually: its “Product UI or visual redesign” route still reaches the same entry point.
- To bc-setup-project: design-framework.md still uses its template only in the absence of a design home.
- From bc-setup-project (contract): scaffold.py names design-framework.md, not the screenshot checklist.
- From bc-setup-project (handoff): starter-items.md still points to existing-app.md and new-work.md; inventories need no change of format.
- From bc-performance-guardrails: its adapted design-page model in design-framework.md is unchanged.
- From bc-usability-testing: its sorter requests principles for visual or wording findings without copying them; it inherits the additions.

**Added elements (item 304).** Adapt the ladder’s need check rather than require another load. [bc-code-review’s Spec reviewer](../bc-code-review/body/SKILL.md) already flags “behavior not requested” from the diff. Design needs an inventory even for additions with no behaviour (a badge or heading), checked against captures. Keep proposals outside the shipped change; a reviewer flags rather than edits. This adds report evidence, not a change to the routing, page or principle contracts above.

**Required report lines (item 308, 2026-12-21; tested, not landed).** Four check lines beside Added elements (confusable pair, shared actions per layout, sticky or overlay control, focus after failure), each taking a result, "not done" or "not applicable: <reason>", because Added elements was the one rule that held and it is a required report line. The delegation sentence names them. Edges: to bc-explain-visually unaffected (diagram routing untouched); `adapts bc-minimal-solution-ladder` unaffected (Added elements text and the `## Report` anchor kept); `depends on bc-setup-project` unaffected (`design-framework.md` untouched); from the stance (loads) unaffected, since it writes into this report; from bc-explain-visually unaffected (its contract is diagram routing); from bc-performance-guardrails unaffected (it copies the `design-framework.md` page model); from bc-setup-project, both edges, unaffected (they name `design-framework.md` and hand off design items, not the report shape); from bc-usability-testing unaffected (it loads bc-design to judge findings with its principles). `concepts/relationships.json` needs no change. The change did not hold under the landing rule (c-v2 B 1/2), so the body on `master` does not carry it. Owner decision 2026-12-21 on the same results: `bc-design-powerful-simplicity` stays deployed.

## Design decisions (2026-12-30)

"First look" shows the finished result to a fresh agent that has only the result and the person's task, then checks its answers against what really happens. The maker knows too much to notice what the screen leaves out. It asks about guesses and next moves rather than naming traps, so it also fits speech and terminals. Fixes change a word, position or form before adding a sentence, to keep the result calm. With nobody to ask, the agent answers from the capture and says so.

One advisor of four dissented: weaker agents may not ask anyone. In the test they did in 12 of 12 runs (1 of 12 without the rule). Left out: a sentence on bare text as a control, which made no difference, and a question about blurred words, which named one trap of one kind of page. [Results](tests/pressure-quiet-has-a-limit-results-2026-12-30.md).

Edges: the stance loads this check; `bc-usability-testing` tests a running product with tasks and is unaffected; the delegation sentence is unchanged. The other edges (`bc-explain-visually`, `bc-minimal-solution-ladder`, `bc-setup-project`, `bc-performance-guardrails`) concern diagrams, the added-elements report and `design-framework.md`, none of which changed. No relationship changes.

## Design decisions (2026-12-31)

**Interfaces that learn from use (item 400).** [The companion](body/learning-from-use.md) holds judgment, not scores or time limits: learn only when it saves more than wrong guesses cost, count real choices once, and leave the person in charge. It covers one person's remembered choices, not recommendation feeds or learning across people.

- **No unasked memory.** The first wording, “don't add learning outside the brief”, still produced recents or usage counts in both runs, as did the current skill. Naming what not to add stopped it.
- **Dismiss one suggestion.** “Let the person correct one suggestion” gave only pause and clear-all. The owner allowed a second rewording, which names the control; it held in 12 of 13 runs.
- **Cut:** comparing checking and recovery effort with a fixed layout. No picker or filter run did it.
- **Known gaps,** accepted by the owner on 2026-12-31. Figures add the [combined check](tests/pressure-learning-combined-2026-12-31.md) and the [regression runs after the list was added](tests/pressure-learning-first-steps-2026-12-31.md):
  - Handoffs: agents left the page out or summarised it, but copy numbered checks well, so the page now ends in nine lines to copy. The list is a short form: it leaves out details such as retries, a target that disappears and the moment clearing counts from. All nine lines arrived in eight of nine handoffs that asked for learning, against none of six with the page alone ([results](tests/pressure-learning-handoff-list-2026-12-31.md)). When the recipient could not read the files, “the filters I use most” became hand-picked filters in all seven runs, current skill included. Four fresh builders, two per version, built nothing: the practice project lacked the host parts their packets described, so whether a packet leads to a working result is unproven. In a handoff with nothing to learn, one of two final packets pointed to the screenshot checklist instead of copying it.
  - Asked to “learn”, agents brought a fixed pair forward when it served everyone, but ranked by use in both runs where each person could have pinned a steady set. Neither weighed guessing against the cost of recovering from it. Whether agents look for existing clues before recording more was not graded. One rewording did not change that and was dropped.
  - Host picker, seven runs: six let a one-use lead change the order; five kept details of failed or retried connections; one kept bare undo IDs after clearing; in one, dismissing a suggestion stopped another from rising; in the five combined-check runs an unsuccessful retry removes the success it names, which that project's rules allow; one still saved every event ID while paused; one dropped learned preferences from a private reply, so saving it could lose earlier learning.
  - Filter project, six runs: clearing held in all, the margin in five; one moved a button on a one-use lead after a restart. Its host sends only completed choices, so discarding failures was not tested there; in extra probes three of four stored them, and all four kept automatic use.
  - No run replayed the whole list of cases the page asks for. Some opened the page only partly or not at all: both opted-in reviews of learned ranking and one denied-history run skipped it.
  - Dismissal was tested as a command to the program, not as a control a person has to find. One palette that may learn a default did not, through a ticket-handling error the current skill also makes.
- **Edges rechecked:** `bc-design-powerful-simplicity` still leaves method to this skill and its body is unchanged. The additions report, design-page scaffold, page model, capture and explanation-diagram routing are unchanged. `bc-usability-testing` judges findings with the principles, which did not change; reviews never reported missing learning as a fault.

## Design decisions (2027-01-02)

**Matching sizes are measured (item 396).** Checklist item 4 now asks for both sizes in pixels, or cells in a terminal text capture, before saying they match, because two sizes can look equal and differ. One fixed action, no tolerance and no image tool.

Edges: `bc-design-powerful-simplicity` inherits the check, and its "checklist 9" reference still points to the same item. `bc-usability-testing` uses the critique principles, which did not change. `bc-explain-visually` (both ways), `bc-minimal-solution-ladder`, `bc-setup-project` (both ways) and `bc-performance-guardrails` concern diagrams, the added-elements report and `design-framework.md`, none of which changed.
