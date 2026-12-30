<div align="center">

# Agent concepts

**Pressure-tested skills that stop coding agents from guessing, cutting corners, and forgetting.**

[![Gate](https://github.com/bendecastro/agent-concepts/actions/workflows/gate.yml/badge.svg)](https://github.com/bendecastro/agent-concepts/actions/workflows/gate.yml)
[![Release](https://badgen.net/github/release/bendecastro/agent-concepts)](https://github.com/bendecastro/agent-concepts/releases)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)

[How it works](#how-these-skills-work) · [The workflow](#the-workflow) · [Install](#install) · [Contributing](#working-on-this-repository)

</div>

---

Leave a coding agent alone for ten minutes and you get the same surprises: silent guesses about what you wanted, 300 lines where one would do, tests that never failed once, and a fresh session tomorrow that remembers none of it.

These skills put real guardrails in the way. Before writing code, the agent settles open questions with you. It proves every test can fail, then hands the diff to a separate agent for review. Plans, decisions and limits live in repository files, so you can step away while work runs through a queue. We pressure-test discipline skills — because a rule an agent can talk itself out of is decoration.

[Install the skills](#install) in **Pi**, **Claude Code**, **Codex**, or other skill-aware coding tools (council skills are Pi-only). Every skill starts with `bc-` so nothing clashes with what you already have, and uninstalling is clean.

<br>

## How these skills work

Seven ideas run through the whole set.

### Settle questions before building

Explore rough ideas first, ask questions one at a time until every decision is settled, and bring real trade-offs to you instead of quietly picking a side.

**Skills:** [bc-grilling](concepts/bc-grilling/body/SKILL.md) · [bc-brainstorming](concepts/bc-brainstorming/body/SKILL.md) · [bc-draft-to-ready](concepts/bc-draft-to-ready/body/SKILL.md) · the [agent kernel](concepts/agent-kernel/body/AGENT-KERNEL.md), a short set of rules loaded in every session

### Test first, and prove the test can fail

Every change starts with a test watched failing before production code is written; on existing code, the agent introduces a temporary break to prove the test catches it. Rule-based logic also gets property-based tests across many generated inputs, formal proof stays opt-in for high-stakes logic, and "done" requires fresh command output rather than a guess.

**Skills:** [bc-tdd](concepts/bc-tdd/body/SKILL.md) · [bc-diagnosing-bugs](concepts/bc-diagnosing-bugs/body/SKILL.md)

### Simple on purpose

Before writing new code, the agent climbs a ladder: does this need to exist, does the project already have it, will the standard library or one line do? What it does build is shaped into small, deep modules with simple interfaces and hidden complexity.

**Skills:** [bc-minimal-solution-ladder](concepts/bc-minimal-solution-ladder/body/SKILL.md) · [bc-codebase-design](concepts/bc-codebase-design/body/SKILL.md)

### Independent checking

A separate fresh agent reviews every change for spec fidelity and code quality. On high-stakes plans, bugs, security or performance audits, you can use several AI models to cross-examine each other's findings.

**Skills:** [bc-code-review](concepts/bc-code-review/body/SKILL.md) · [bc-ready-to-done](concepts/bc-ready-to-done/body/SKILL.md) · the [council skills](#running-several-agents)

### Work lives in files, not chat

Plans, work items, decisions and handoff notes live in the repository, surviving crashes and session boundaries so the next agent or a dashboard can read them.

**Skills:** [bc-setup-project](concepts/bc-setup-project/body/SKILL.md) · [bc-handoff](concepts/bc-handoff/body/SKILL.md) · [bc-swarm](concepts/bc-swarm/body/SKILL.md) · [bc-wiki-maintain](concepts/bc-wiki-maintain/body/SKILL.md) · the [work-data format](concepts/bc-setup-project/body/work-data.md) a dashboard reads

### Keep the project consistent, and stop it getting worse

Shared colours, sizes and wording live in `docs/design/` and are verified with screenshots before a UI change ships. Speed, size and layering limits live in `docs/guardrails/README.md` by default. Cheap checks and short versions of slow checks, where available, run on every change. Full slow checks run before release or on demand. The agent asks before loosening a limit.

**Skills:** [bc-design](concepts/bc-design/body/SKILL.md) · [bc-performance-guardrails](concepts/bc-performance-guardrails/body/SKILL.md)

### Instructions are sourced, tested and improved from use

Each concept records its sources ([hard rules](AGENTS.md)). Pressure tests challenge the agent with scripted excuses ("we're in a rush", "just trust me"). Some shipped skills have failed or untested scenarios. See the [test results and known gaps](docs/status.md). At the end of a session, the agent can review what slowed it down and propose tighter checks or skill updates.

**Skills:** [bc-self-improve](concepts/bc-self-improve/body/SKILL.md) · [bc-prompting-agents](concepts/bc-prompting-agents/body/SKILL.md)

<br>

## The workflow

`bc-setup-project` needs `python3` on your PATH. Commands below are written `/<name>`; in Pi, type `/skill:<name>`.

```mermaid
flowchart LR
    A["Set up<br/><code>/bc-setup-project</code>"] --> B["Plan<br/><code>/bc-draft-to-ready</code><br/>you answer questions"]
    B --> C["Build<br/>test first"]
    C --> D["Review<br/>fresh eyes"]
    D --> E["Merged"]
    D -- "changes needed" --> C
```

Prepare your project with `/bc-setup-project`, talk through the plan with `/bc-draft-to-ready`, and let your agent build. It finishes work already under way before taking the next planned item, ticks off each step as it lands, and asks whenever something is unclear.

> [!TIP]
> **Working while you are away.** `/bc-ready-to-done` keeps the same work moving when you step away. It takes only items in `work/1-ready/` (moved there by `/bc-draft-to-ready` once they are fully planned) or GitHub issues labelled `ready-for-agent`, because you already settled their questions. It claims each item so two agents never collide, builds in a separate copy of the project, and has other agents review every step before merging. When a genuine decision comes up, it sets the item aside with your question and moves on.

<br>

### Running it as a software factory

The loop above builds one change at a time. To keep a whole project healthy as agents work on it day after day, run these skills on a simple rhythm. The three main skills are named for where they take the work: idea to draft, draft to ready, ready to done.

**Once, when you start a project**
- `/bc-setup-project` gets the project ready for agents.

**For each idea**
- `/bc-idea-to-draft` turns a new idea (from chat, ideas file or a GitHub issue) into a draft.
- `/bc-council-create-plan` for a large or risky idea, having several AI models each design a plan on their own before you settle the trade-offs and one of them writes it up (Pi only).
- `/bc-draft-to-ready` settles open questions and turns the draft into planned work.
- `/bc-ready-to-done` to build while you are away.

**At the end of each session**
- `/bc-self-improve` suggests tweaks to skills, checks or tools so the next session goes better.

**Regularly, as the code grows**
- `/bc-improve-codebase-architecture` finds parts that would be simpler if reshaped.
- `/bc-audit-performance` agrees on what should be fast, measures it when your project can run locally, and plans the fixes you pick. It works across project types; production-only behavior is outside the audit.
- `/bc-audit-tests-and-ci` finds what your tests, local gate and CI cost, catch and miss, and proposes changes you pick from.
- `/bc-find-bugs` hunts for bugs in the newest or busiest code and proves each with a failing test.
- `/bc-work-sync` reviews the ideas file and checks that planned work still matches the project docs.

**As needed**

| Situation | Run |
|---|---|
| A release is coming, or the code handles logins, payments or personal data | `/bc-security-audit` |
| Before a release, or after big changes to what users see and click | `/bc-usability-testing` |
| The project's agent notes contradict each other or have gone stale | `/bc-wiki-maintain` |

```mermaid
flowchart TD
    setup["Once, at the start<br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-setup-project</span>"] --> idea & issue
    idea(["<span style='font-size:22px;font-weight:bold;padding:6px 14px;display:inline-block;white-space:nowrap'>Your idea</span>"]) --> intake
    issue(["GitHub issue"]) --> intake
    intake["Sort<br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-idea-to-draft</span>"] --> drafts[("Drafts")]
    intake -. "#nbsp;keep, park or drop#nbsp;" .-> exits(["Other exits"])
    drafts --> plan
    drafts -. "#nbsp;large or risky#nbsp;" .-> council["<span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-council-create-plan</span>"]
    council -.-> plan
    plan["Plan<br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-draft-to-ready</span>"] --> queue[("Ready work")]
    queue --> build["Build and review<br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-ready-to-done</span><br/>when you are away"]
    build --> merged(["Merged"])
    merged -- "#nbsp;as the code grows#nbsp;" --> sweep["<span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-improve-codebase-architecture</span><br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-audit-performance</span><br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-audit-tests-and-ci</span><br/><span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-find-bugs</span>"]
    sweep -- "#nbsp;findings#nbsp;" --> queue
    build -- "#nbsp;end of session#nbsp;" --> improve["<span style='color:dodgerblue;font-weight:bold;font-family:monospace;white-space:nowrap'>/bc-self-improve</span>"]
    improve -- "#nbsp;better skills and checks#nbsp;" --> build
```

**What you get out is what you put in.** The quality of what you ship follows the care you put into it. This factory is not a button that turns ideas into finished software: the skills do the work you ask for, and only that. If you never run `/bc-audit-performance`, nobody measures speed, and your product will not become fast by accident. If you never use and test what you ship, you will ship slop. And when a bug gets out anyway, fix it, then talk it through with your agent: what would have caught it? A test, a guardrail, a change to a skill? That is how both your checks and the product get better.

<br>

### The skills, stage by stage

Each skill writes its output to files or GitHub issues, so the next step never needs the same session. See how the planning skills connect in [pipeline.md](docs/guides/pipeline.md).

Skills marked `/name` are ones you type yourself (`/skill:name` in Pi); the rest load automatically when they fit. Skills linked to [workflows.md](docs/guides/workflows.md) have a fuller guide there (when to run, what it asks, what you get back).

<details>
<summary><b>Set up</b> — get a project ready for agents</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-setup-project](concepts/bc-setup-project/body/SKILL.md) | Prepares a project for agents. For code, operations and hybrid projects it adds folders for work and docs, and a gate stub you fill in. It preserves existing CI and adds a GitHub Actions gate workflow only if Actions is already configured or you opt in. Learning and knowledge projects keep their existing vault. Setup only overwrites files if you ask (`--force`, `--force-root`). | [`/bc-setup-project`](docs/guides/workflows.md#bc-setup-project) |
| [bc-using-git-worktrees](concepts/bc-using-git-worktrees/body/SKILL.md) | Gives a piece of work its own separate copy of the project so unfinished changes never collide with what you are working on, then tidies the copy away afterwards. | automatically |

</details>

<details>
<summary><b>Decide and plan</b> — turn an idea into settled, agent-ready work</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-grilling](concepts/bc-grilling/body/SKILL.md) | Asks you questions one at a time until every decision in a plan is made, so the agent never has to guess what you wanted. | automatically |
| [bc-brainstorming](concepts/bc-brainstorming/body/SKILL.md) | Explores an idea with you, its options and trade-offs, before anyone commits to a plan. | automatically |
| [bc-domain-modeling](concepts/bc-domain-modeling/body/SKILL.md) | Pins down the words your project uses so everyone, agents included, means the same thing by them. Keeps a glossary and a record of hard decisions. | automatically |
| [bc-prd-drafting](concepts/bc-prd-drafting/body/SKILL.md) | Writes up what was already decided in the conversation as a requirements document, without asking you again. | automatically |
| [bc-writing-plans](concepts/bc-writing-plans/body/SKILL.md) | Turns agreed requirements into a step-by-step build plan before any code is touched. | automatically |
| [bc-plan-slicing](concepts/bc-plan-slicing/body/SKILL.md) | Cuts a plan into small pieces that each work end to end on their own, ordered by what depends on what, so an agent can pick one up and finish it. | automatically |
| [bc-draft-to-ready](concepts/bc-draft-to-ready/body/SKILL.md) | Runs the whole planning sequence in one go: questions, requirements, then slicing into work items. For a settled design, it asks only what is still open; it opens GitHub issues only if the project already uses them or you ask. | `/bc-draft-to-ready` |
| [bc-to-spec](concepts/bc-to-spec/body/SKILL.md) | Turns what you have discussed into a written spec on GitHub. | [`/bc-to-spec`](docs/guides/workflows.md#bc-to-spec-and-bc-to-tickets) |
| [bc-to-tickets](concepts/bc-to-tickets/body/SKILL.md) | Breaks a plan into GitHub issues that agents can each pick up on their own. | [`/bc-to-tickets`](docs/guides/workflows.md#bc-to-spec-and-bc-to-tickets) |
| [bc-idea-to-draft](concepts/bc-idea-to-draft/body/SKILL.md) | Turns a new idea (from chat, ideas file or a GitHub issue) into a draft, filing only what you confirm. | [`/bc-idea-to-draft`](docs/guides/workflows.md#bc-idea-to-draft) |
| [bc-prototype](concepts/bc-prototype/body/SKILL.md) | Builds a quick, throwaway version to answer a design question ("would this work?", "which layout reads better?") before real work starts. | [`/bc-prototype`](docs/guides/workflows.md#bc-prototype) |

</details>

<details>
<summary><b>Build</b> — write the code, test first, and keep it consistent</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-tdd](concepts/bc-tdd/body/SKILL.md) | Test-driven development: write the test first and watch it fail, then write the code. Logic with clear rules also gets tests that try many inputs automatically; formal proof only where you turn it on. | automatically |
| [bc-executing-plans](concepts/bc-executing-plans/body/SKILL.md) | Works through a written plan step by step in the current session. | automatically |
| [bc-subagent-driven-development](concepts/bc-subagent-driven-development/body/SKILL.md) | Works through a written plan by giving each step to a fresh helper agent, with a review after each one. | automatically |
| [bc-ready-to-done](concepts/bc-ready-to-done/body/SKILL.md) | Builds the work you already planned and settled while you are away, with every step reviewed by a separate agent before it is merged. | [`/bc-ready-to-done`](docs/guides/workflows.md#bc-ready-to-done) |
| [bc-continue-work-sequence](concepts/bc-continue-work-sequence/body/SKILL.md) | Continues the order of work you saved for a project, one step at a time, and stops at the next break. It starts only when you say so. | [`/bc-continue-work-sequence`](docs/guides/workflows.md#bc-continue-work-sequence) |
| [bc-finishing-development-branch](concepts/bc-finishing-development-branch/body/SKILL.md) | When a piece of work is done, helps you decide whether to merge it, open a pull request, keep it for later or throw it away. | automatically |
| [bc-design](concepts/bc-design/body/SKILL.md) | Keeps what users see consistent in `docs/design/`: colours, sizes and wording are defined once and reused, and visual changes require screenshots and critique. | automatically |
| [bc-design-powerful-simplicity](concepts/bc-design-powerful-simplicity/body/SKILL.md) | Opt-in design stance on top of bc-design: remove before hiding, hide before cluttering, power in layers. [Some checks failed](concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md). | when you opt in |
| [bc-minimal-solution-ladder](concepts/bc-minimal-solution-ladder/body/SKILL.md) | Stops the agent from building more than needed. Before writing code it asks: does this need to exist? Does the project already have it? Would one line do? It stops at the first yes. | automatically |
| [bc-safe-runs](concepts/bc-safe-runs/body/SKILL.md) | Provides the Schedule format for slow steps, keeps runs and temporary files from filling the disk, and removes worktrees only once their work is proven safe elsewhere. | automatically |
| [bc-performance-guardrails](concepts/bc-performance-guardrails/body/SKILL.md) | Sets speed, size and structure limits in the project’s guardrail home (`docs/guardrails/README.md` by default) with [cheap checks on every change and short forms of slow checks where available](concepts/bc-performance-guardrails/body/SKILL.md#choose-a-cadence). Adds a check with a regression fix if it could have caught the regression. | automatically |

</details>

<details>
<summary><b>Check and review</b> — review changes, find bugs and security holes, speed things up</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-code-review](concepts/bc-code-review/body/SKILL.md) | Reviews a change with fresh eyes: does it do what was asked, and is it well made? Also helps decide which review comments to act on. | automatically |
| [bc-diagnosing-bugs](concepts/bc-diagnosing-bugs/body/SKILL.md) | Finds the real cause of a bug by first making it happen on demand, then fixes it with a test that keeps it from coming back. | [`/bc-diagnosing-bugs`](docs/guides/workflows.md#bc-diagnosing-bugs) |
| [bc-find-bugs](concepts/bc-find-bugs/body/SKILL.md) | Goes looking for bugs nobody has reported yet in a part of the code, and proves each one with a failing test. | [`/bc-find-bugs`](docs/guides/workflows.md#bc-find-bugs-and-bc-council-find-bugs) |
| [bc-security-audit](concepts/bc-security-audit/body/SKILL.md) | Looks for security holes, answers security questions, and in a full audit proves each finding before reporting it. Council version: [`/bc-council-audit-security`](docs/guides/workflows.md#bc-council-audit-security). | automatically for security questions; [`/bc-security-audit`](docs/guides/workflows.md#bc-council-audit-security) for a full audit |
| [bc-audit-performance](concepts/bc-audit-performance/body/SKILL.md) | Measures what should be fast against agreed targets when your project can run locally. Works across project types, says what it couldn't assess (including production-only behavior), and plans the fixes you pick with checks against regressions. Council version: [`/bc-council-audit-performance`](docs/guides/workflows.md#bc-audit-performance-and-bc-council-audit-performance). | [`/bc-audit-performance`](docs/guides/workflows.md#bc-audit-performance-and-bc-council-audit-performance) |
| [bc-audit-tests-and-ci](concepts/bc-audit-tests-and-ci/body/SKILL.md) | Looks at your tests, local checks and CI: what each costs in time, what it has caught and what slipped past it. Proposes simpler checks and how often to run each, and plans only the ones you pick. A project with no checks yet is sent to `/bc-setup-project`. | [`/bc-audit-tests-and-ci`](docs/guides/workflows.md#bc-audit-tests-and-ci) |
| [bc-optimize-code](concepts/bc-optimize-code/body/SKILL.md) | Makes code faster or smaller in measured steps, keeping a change only when the measurement shows a real gain and nothing broke. | [`/bc-optimize-code`](docs/guides/workflows.md#bc-optimize-code) |
| [bc-usability-testing](concepts/bc-usability-testing/body/SKILL.md) | Has agents try the real app like different users in a throwaway copy, checks every problem a second time on another model, and shows you a report with screenshots. | [`/bc-usability-testing`](docs/guides/workflows.md#bc-usability-testing) |

</details>

<details>
<summary><b>Improve the codebase</b> — make code simpler, writing clearer, and the next session better</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-codebase-design](concepts/bc-codebase-design/body/SKILL.md) | Shapes code into parts with a simple outside and the complexity hidden inside, so it is easy to use, test and change. | automatically |
| [bc-improve-codebase-architecture](concepts/bc-improve-codebase-architecture/body/SKILL.md) | Looks over a codebase for parts that would be simpler if reshaped, shows you the options, and plans the one you pick. | [`/bc-improve-codebase-architecture`](docs/guides/workflows.md#bc-improve-codebase-architecture-and-bc-council-improve-architecture) |
| [bc-unslop](concepts/bc-unslop/body/SKILL.md) | Makes writing stop sounding machine-written: cuts filler, hype and stock phrases, and puts real details back in their place. | automatically |
| [bc-self-improve](concepts/bc-self-improve/body/SKILL.md) | Looks back at a session and suggests changes to the checks, skills or tools that would make the next one go faster or with fewer mistakes. | [`/bc-self-improve`](docs/guides/workflows.md#bc-self-improve) |

</details>

<details>
<summary><b>Keep track of the work</b> — pick up where you left off and see what is happening</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-handoff](concepts/bc-handoff/body/SKILL.md) | Writes down where a session got to, so another session, agent or day can pick up right where it left off. | automatically |
| [bc-file-findings](concepts/bc-file-findings/body/SKILL.md) | Turns the findings you picked from a review, bug hunt or audit into planned work items; the audit skills use it, you do not run it directly. | automatically |
| [bc-work-sync](concepts/bc-work-sync/body/SKILL.md) | Reviews ideas and checks planned work against the project docs. Proposes idea verdicts and fixes before changing anything. | [`/bc-work-sync`](docs/guides/workflows.md#bc-work-sync) |

**Dashboard.** Each project's work items are machine-readable. `python3 .bc-agent/scripts/work_index.py --json` prints every item as JSON (stage, steps, blockers, holding agent, review and gate results, time and cost), and the optional `python3 .bc-agent/scripts/work_spent.py <item>` estimates one item's time and cost from session files. See the [work-data reference](concepts/bc-setup-project/body/work-data.md) for fields and [workflows.md § Building your own dashboard](docs/guides/workflows.md#building-your-own-dashboard) to build a dashboard on them.

</details>

<details>
<summary><b>Writing, knowledge and learning</b> — docs, clear writing, research, notes and learning</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-codebase-docs](concepts/bc-codebase-docs/body/SKILL.md) | Keeps a project's documentation true: each fact is written in one place, describes how things are now, and is updated in the same change as the code. | automatically |
| [bc-plain-language](concepts/bc-plain-language/body/SKILL.md) | Writes or reviews text so the people it is for can find what they need, understand it and act on it. | automatically |
| [bc-explain-visually](concepts/bc-explain-visually/body/SKILL.md) | Explains how something works with the smallest picture that makes it clear, such as a short diagram. | automatically |
| [bc-teach](concepts/bc-teach/body/SKILL.md) | Teaches you a subject over many sessions, keeps notes of what you learned, and brings back old material so it sticks. | [`/bc-teach`](docs/guides/workflows.md#bc-teach) |
| [bc-wiki-maintain](concepts/bc-wiki-maintain/body/SKILL.md) | Keeps a project's agent notes healthy: finds broken or contradicting notes and promotes what is worth keeping, without silently rewriting anything. | [`/bc-wiki-maintain`](docs/guides/workflows.md#bc-wiki-maintain) |
| [bc-research](concepts/bc-research/body/SKILL.md) | Researches a technical question in trustworthy original sources, such as official documentation, and cites them. | automatically |
| [bc-prompting-agents](concepts/bc-prompting-agents/body/SKILL.md) | A collection of proven wording for writing instructions to agents, used when writing or improving skills like these. | automatically |
| [bc-naming-things](concepts/bc-naming-things/body/SKILL.md) | Helps choose clear names for the things in a project and its code. | automatically |

</details>

<a name="running-several-agents"></a>
<details>
<summary><b>Running several agents</b> — split work across helpers, or have several AI models debate</summary>

| Skill | What it does | How it starts |
|---|---|---|
| [bc-swarm](concepts/bc-swarm/body/SKILL.md) | Splits a big investigation across multiple helper agents working in parallel, and saves each result to a file so nothing is lost if a session dies. | [`/bc-swarm`](docs/guides/workflows.md#bc-swarm) |
| [bc-dispatching-parallel-agents](concepts/bc-dispatching-parallel-agents/body/SKILL.md) | How to hand separate tasks to several agents at once: what each one needs to know and how to put their results together. | automatically |
| [bc-durable-subagents](concepts/bc-durable-subagents/body/SKILL.md) | Keeps subagent work recoverable by recording where results and commits are saved, and checks for those records before restarting interrupted work. | automatically |

**Council skills** (Pi only; need [`pi-subagents`](https://www.npmjs.com/package/pi-subagents)): put the same question to several models and have them cross-examine each other's answers. Most council skills wrap another skill. The plan creation council runs its own sequence.

| Skill | What it does | How it starts |
|---|---|---|
| [bc-council-mode](concepts/bc-council-mode/body/SKILL.md) | Puts one question to several different AI models, has them challenge each other's answers, and brings you the result. | [Run in Pi](docs/guides/workflows.md#council-skills) |
| [bc-council-chain](concepts/bc-council-chain/body/SKILL.md) | Shared recipe for the challenge and audit councils and the bug and architecture reviews; you do not run it directly. | automatically |
| [bc-council-create-plan](concepts/bc-council-create-plan/body/SKILL.md) | Advisors propose independent plans from your idea or draft. You settle tradeoffs and approve the winner. One advisor drafts it and the others check it. | [`/bc-council-create-plan`](docs/guides/workflows.md#bc-council-create-plan) |
| [bc-council-challenge-plan](concepts/bc-council-challenge-plan/body/SKILL.md) | Has several models attack a plan for wrong assumptions, missed cases and cheaper routes before it is built. You only answer the objections that survive. | [`/bc-council-challenge-plan`](docs/guides/workflows.md#bc-council-challenge-plan) |
| [bc-council-find-bugs](concepts/bc-council-find-bugs/body/SKILL.md) | Bug hunting with several models, each searching from a different angle and checking the others' finds. | [`/bc-council-find-bugs`](docs/guides/workflows.md#bc-find-bugs-and-bc-council-find-bugs) |
| [bc-council-audit-security](concepts/bc-council-audit-security/body/SKILL.md) | A security audit with several models, each attacking different weak points and trying to disprove the others' findings. | [`/bc-council-audit-security`](docs/guides/workflows.md#bc-council-audit-security) |
| [bc-council-improve-architecture](concepts/bc-council-improve-architecture/body/SKILL.md) | Several models propose ways to reshape the code, cross-examine each other, and rank the ideas they agree are best. | [`/bc-council-improve-architecture`](docs/guides/workflows.md#bc-improve-codebase-architecture-and-bc-council-improve-architecture) |
| [bc-council-audit-performance](concepts/bc-council-audit-performance/body/SKILL.md) | Runs the same local audit against agreed targets. Several models challenge each other's findings and rank the fixes worth making. | [`/bc-council-audit-performance`](docs/guides/workflows.md#bc-audit-performance-and-bc-council-audit-performance) |

</details>

The [agent kernel](concepts/agent-kernel/body/AGENT-KERNEL.md) supplies always-on rules for how the agent behaves and checks its work. The Pi, Claude Code and Codex installs include it; for other agents, [install the optional kernel](#optional-agent-kernel) separately.

Every concept is listed in [index.md](index.md). To see how agents test the code they change, read [workflows.md § How the skills test code](docs/guides/workflows.md#how-the-skills-test-code).

<br>

## Install

Pick your agent, open its box, and paste the command. Each installs a **release** — a fixed, named version (its name, such as `v0.23.0`, is called a tag) — not the newest code, which can hold unfinished work. The newest release is `v0.23.0`; if the [releases page](https://github.com/bendecastro/agent-concepts/releases) lists a newer tag, use it in place of `v0.23.0`.

| Agent | Method |
|---|---|
| Pi (recommended) | [Pi package](#pi) |
| Claude Code | [Claude Code plugin](#claude-code) |
| Codex | [Codex plugin](#codex) |
| Any other agent (Cursor, Gemini CLI, GitHub Copilot, …) | [`npx skills`](#other-agents-npx-skills) |
| An agent that cannot load skills | [bootstrap prompt](docs/guides/bootstrap.md) |
| Contributors | [install from a checkout](#install-from-a-checkout-contributors) |

Details and known problems for each agent live in [harnesses.md](docs/guides/harnesses.md); prompts for agents without skill loading live in [bootstrap.md](docs/guides/bootstrap.md).

> [!IMPORTANT]
> - **Pick one method per agent.** Two methods install each skill twice. Several agents also read `~/.agents/skills/`; the contributor install and `npx skills -a pi` both write there.
> - **After installing, start a new agent session.** Open sessions do not see new skills.

**Report a problem:** an install that fails or a skill that misfires goes in a [new issue](https://github.com/bendecastro/agent-concepts/issues/new/choose); a security problem goes privately through [SECURITY.md](SECURITY.md).

<a name="pi"></a>
<details open>
<summary><b>Pi</b> — recommended: the only agent that runs every skill</summary>

**Install** — the skills, the agent kernel, and the pipeline's roles from npm, plus [`pi-subagents`](https://www.npmjs.com/package/pi-subagents) 0.91.0 or later, which runs the council and pipeline skills (`pi update --extensions` updates an older version):

```bash
pi install npm:agent-concepts
pi install npm:pi-subagents
```

The council skills run only in Pi, through `pi-subagents`; other install methods include them, but they do not run there.

<details>
<summary>Try a release early, or stay on one release</summary>

`pi install npm:agent-concepts` installs the release on npm's `latest` tag, and `pi update --extensions` moves you to each new one. A new release passes an end-to-end test before it is published, goes first to the `next` tag, and moves to `latest` after an install check; to try it before then, install `pi install npm:agent-concepts@next`, which `pi update --extensions` keeps on `next`. To stay on one release instead, name its version (updates then skip it): `pi install npm:agent-concepts@0.23.0`, or from GitHub by tag, `pi install git:github.com/bendecastro/agent-concepts@v0.23.0`.

</details>

The package includes the [agent kernel](#optional-agent-kernel) as a Pi extension; to turn it off, disable that extension in `pi config`.

**Update** to the newest release (a pinned install stays where it is):

```bash
pi update --extensions
```

**Uninstall** (use the same source you installed; also run `pi remove npm:pi-subagents` if nothing else uses it):

```bash
pi remove npm:agent-concepts
```

</details>

<a name="claude-code"></a>
<details>
<summary><b>Claude Code</b></summary>

**Install** — adds this repository as a plugin source and installs the skills plugin and the [agent kernel](#optional-agent-kernel) (requires `python3`):

```bash
claude plugin marketplace add bendecastro/agent-concepts#v0.23.0 && \
  claude plugin install -y agent-concepts@agent-concepts && \
  claude plugin install agent-kernel@agent-concepts --scope user
```

To skip the kernel, leave out the last line.

**Refresh** (stays on the release you installed):

```bash
claude plugin marketplace update agent-concepts && \
  claude plugin update agent-concepts@agent-concepts
```

**To move to a newer release**, uninstall, then install again with the new tag.

**Uninstall:**

```bash
claude plugin uninstall agent-kernel@agent-concepts --scope user && \
  claude plugin uninstall agent-concepts@agent-concepts && \
  claude plugin marketplace remove agent-concepts
```

</details>

<a name="codex"></a>
<details>
<summary><b>Codex</b></summary>

**Install:**

```bash
codex plugin marketplace add bendecastro/agent-concepts --ref v0.23.0 && \
  codex plugin add agent-concepts@agent-concepts && \
  codex plugin add agent-kernel@agent-concepts
```

This also installs the [agent kernel](#optional-agent-kernel). Trust its SessionStart hook in `/hooks`, or the kernel does not load.

**Refresh** (stays on the release you installed):

```bash
codex plugin marketplace upgrade agent-concepts && \
  codex plugin add agent-concepts@agent-concepts && \
  codex plugin add agent-kernel@agent-concepts
```

**To move to a newer release**, uninstall, then install again with the new tag.

**Uninstall:**

```bash
codex plugin remove agent-concepts@agent-concepts && \
  codex plugin remove agent-kernel@agent-concepts && \
  codex plugin marketplace remove agent-concepts
```

</details>


<a name="other-agents-npx-skills"></a>
<details>
<summary><b>Other agents (<code>npx skills</code>)</b></summary>

Use the [`skills` command-line tool](https://github.com/vercel-labs/skills) through `npx`, which comes with [Node.js](https://nodejs.org) and downloads and runs a tool in one step. `-g` installs for you in every project; `-y` skips the prompts. Skills land in `~/.agents/skills/`, which Codex and Pi also read, so they show up there too, and removing them for one agent leaves them in place for the others.

You can install one skill, a pack (one skill plus every skill it needs) or all of them. See [what each install gives you](#what-each-install-gives-you) and [the commands for single skills and packs](docs/guides/install-packs.md).

Pick your `<agent>` id (or look up another id in [the `skills` agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)) and kernel instructions path:

| Agent | `<agent>` id | Kernel instructions path |
|---|---|---|
| Cursor | `cursor` | `AGENTS.md` (run in each project root; commits into project history) |
| Gemini CLI | `gemini-cli` | `~/.gemini/GEMINI.md` |
| GitHub Copilot | `github-copilot` | `~/.copilot/copilot-instructions.md` (VS Code: `.github/copilot-instructions.md`) |
| OpenCode | `opencode` | `~/.config/opencode/AGENTS.md` (V1; for V2 plugin see [Optional agent kernel](#optional-agent-kernel)) |
| Any other agent | `<agent>` | `/path/to/instructions.md` |

**Install all public skills** (replace `<agent>`):

```bash
npx -y skills add bendecastro/agent-concepts@v0.23.0 -g -a <agent> -y \
  --skill bc-audit-performance bc-audit-tests-and-ci bc-brainstorming \
  bc-code-review bc-codebase-design \
  bc-codebase-docs bc-continue-work-sequence bc-council-audit-performance \
  bc-council-audit-security \
  bc-council-chain bc-council-challenge-plan bc-council-create-plan \
  bc-council-find-bugs \
  bc-council-improve-architecture bc-council-mode bc-delegate-investigation \
  bc-design bc-design-powerful-simplicity bc-diagnosing-bugs \
  bc-dispatching-parallel-agents bc-domain-modeling \
  bc-draft-to-ready bc-durable-subagents bc-executing-plans bc-explain-visually \
  bc-file-findings bc-find-bugs bc-finishing-development-branch bc-grilling \
  bc-handoff bc-idea-to-draft bc-improve-codebase-architecture \
  bc-minimal-solution-ladder bc-naming-things bc-optimize-code \
  bc-performance-guardrails bc-pipeline-to-done bc-plain-language \
  bc-plan-slicing bc-plan-to-pipeline bc-prd-drafting bc-prompting-agents \
  bc-prototype bc-ready-to-done bc-research bc-safe-runs bc-security-audit \
  bc-self-improve bc-setup-project bc-subagent-driven-development bc-swarm \
  bc-tdd bc-teach bc-to-spec bc-to-tickets bc-triage bc-ui-design bc-unslop \
  bc-usability-testing bc-using-git-worktrees bc-wiki-maintain bc-work-sync \
  bc-writing-plans
```

**Uninstall** (use the same `-a <agent>`):

```bash
npx -y skills remove -g -a <agent> -y \
  --skill bc-audit-performance bc-audit-tests-and-ci bc-brainstorming \
  bc-code-review bc-codebase-design \
  bc-codebase-docs bc-continue-work-sequence bc-council-audit-performance \
  bc-council-audit-security \
  bc-council-chain bc-council-challenge-plan bc-council-create-plan \
  bc-council-find-bugs \
  bc-council-improve-architecture bc-council-mode bc-delegate-investigation \
  bc-design bc-design-powerful-simplicity bc-diagnosing-bugs \
  bc-dispatching-parallel-agents bc-domain-modeling \
  bc-draft-to-ready bc-durable-subagents bc-executing-plans bc-explain-visually \
  bc-file-findings bc-find-bugs bc-finishing-development-branch bc-grilling \
  bc-handoff bc-idea-to-draft bc-improve-codebase-architecture \
  bc-minimal-solution-ladder bc-naming-things bc-optimize-code \
  bc-performance-guardrails bc-pipeline-to-done bc-plain-language \
  bc-plan-slicing bc-plan-to-pipeline bc-prd-drafting bc-prompting-agents \
  bc-prototype bc-ready-to-done bc-research bc-safe-runs bc-security-audit \
  bc-self-improve bc-setup-project bc-subagent-driven-development bc-swarm \
  bc-tdd bc-teach bc-to-spec bc-to-tickets bc-triage bc-ui-design bc-unslop \
  bc-usability-testing bc-using-git-worktrees bc-wiki-maintain bc-work-sync \
  bc-writing-plans
```

**Optional [agent kernel](#optional-agent-kernel)** (needs Python 3.9+; Windows is not supported — use the path from the table above):

```bash
npx -y agent-concepts@0.23.0 kernel install <instructions-path>
```

Remove it with `npx -y agent-concepts@0.23.0 kernel remove <instructions-path>`; this deletes only the kernel's marked block.

**Refresh, for every agent** (stays on the release you installed):

```bash
npx -y skills update -g -y
```

**To move to a newer release**, run the install command again with the new tag; it replaces each skill it names. A skill dropped or renamed in the new release stays until you remove it with `npx -y skills remove -g -y --skill <old-name>`, which removes it for every agent; the [changelog](CHANGELOG.md) lists the names.

</details>

<a name="install-from-a-checkout-contributors"></a>
<details>
<summary><b>Install from a checkout (contributors)</b></summary>
This links the skills to a local copy of this repository so your edits take effect at once. It tracks the newest code instead of a release, so expect unfinished work, and do not combine it with a method above for the same agent.

You need Git and Python 3. To run the repository's checks (`scripts/gate`), also install `pytest` and `hypothesis`, for example with `pip install pytest hypothesis`.

**Install** — clones the repository, saves the path for future terminals, and links the skills (requires bash or zsh as your login shell):

```bash
case "$SHELL" in */bash) rc="$HOME/.bashrc" ;; */zsh) rc="$HOME/.zshrc" ;; *) echo "Set SHELL to bash or zsh first" >&2; false ;; esac && \
  git clone https://github.com/bendecastro/agent-concepts.git agent-concepts && \
  cd agent-concepts && \
  export AGENT_CONCEPTS="$PWD" && \
  printf 'export AGENT_CONCEPTS=%q\n' "$AGENT_CONCEPTS" >> "$rc" && \
  python3 scripts/deploy-local-skills.py
```

**Refresh** (from the checkout; `git pull` can fail on local changes):

```bash
cd "$AGENT_CONCEPTS" && git pull --ff-only && python3 scripts/deploy-local-skills.py
```

**Uninstall** keeps the checkout and shell setting. In the selected skill folders it removes every link to a skill body in this checkout or your private concepts folder, including links you made by hand. Add `--dry-run` to preview removals:

```bash
cd "$AGENT_CONCEPTS" && python3 scripts/deploy-local-skills.py --uninstall
```

The script makes symlinks (shortcuts pointing to a folder). Its options:

- `--dry-run` shows what would change without changing anything.
- `--force` replaces existing files that are not symlinks; it does not replace folders.
- `--harness {all,pi,claude}` picks which of the Pi and Claude Code folders are written. The shared `~/.agents/skills/` folder is always written.
- `--skip NAME` skips a skill and all its old names. Give an old name to skip only that name. Repeat for more. Existing links stay in place.

A symlink pointing to a skill this checkout does not own is reported and left alone. The links are relative so the checkout can live anywhere, and concepts whose `CONCEPT.md` says `deployed: no` are skipped.

</details>

<br>

### What each install gives you

| You install | What you get |
|---|---|
| One skill | That skill's instructions and files. A skill with no dependencies is complete on its own. Most others fall back to a shorter method, or stop and name the pack to install. |
| A [pack](docs/guides/install-packs.md) | One skill plus every skill it needs. |
| All public skills | Every skill, so each one finds the others. The council skills still run only in Pi. |
| Any of these, plus the [kernel](#optional-agent-kernel) | The same skills, plus rules that apply in every session, including those where no skill runs. |

The skills are meant to work without the kernel.

If your agent can push or post to your repository, tell it to ask first, or require approval for `git push` and `gh`.

`npx skills` never installs the kernel. The Pi, Claude Code and Codex installs include it, and [the next section](#optional-agent-kernel) shows how to add or remove it.

<br>

### Optional agent kernel

The kernel is a short instruction file loaded into every session, whatever the task: answer questions before editing, check claims before reporting them, keep changes small, and ask before choices you might weigh differently. The [Pi package](#pi), [Claude Code install](#claude-code) and [Codex install](#codex) include it; for other agents it is a separate, optional install.

<details>
<summary><b>Install, disable or remove the kernel</b> (Claude Code, Codex, OpenCode, other agents)</summary>

Claude Code and Codex install the kernel with their skills, from the same release tag; for the other agents, use the `npx` command below or a local Agent Concepts checkout. Use one kernel source per agent: a package, a manual include or a marked block, not several. To pin the kernel, check out a release tag that contains the kernel package, or a full commit SHA, in a dedicated checkout and use that path; to upgrade, select another revision and refresh or reinstall from it.

| Harness | Install | Disable | Remove |
|---|---|---|---|
| Pi 1.6.1+ | Included in the [Pi package](#pi). Only with the contributor install (no package): from the checkout root, `pi install ./packages/agent-kernel-pi`. | Disable the kernel extension in `pi config`. | Package: remove the package. Standalone: from the same checkout root, `pi remove ./packages/agent-kernel-pi`. |
| Claude Code (requires `python3`) | Included in the [Claude Code install](#claude-code); no checkout needed. | `claude plugin disable agent-kernel@agent-concepts --scope user`. | `claude plugin uninstall agent-kernel@agent-concepts --scope user`. Keep the marketplace if you still use its skills. |
| Codex (requires `python3`) | Included in the [Codex install](#codex); no checkout needed. Review and trust the SessionStart hook with `/hooks`; it won't load until trusted. | Disable the kernel plugin in `/plugins`. | `codex plugin remove agent-kernel@agent-concepts`. Keep the marketplace if you still use its skills. |
| OpenCode V2 | In global `opencode.json(c)`, add the absolute path to `packages/agent-kernel-opencode/` to `plugins`. | Delete that entry from `plugins`; leave the package files in place to re-enable later. | Delete the same entry; the checkout can stay. |
| OpenCode V1 | In global `opencode.json(c)`, add the absolute path to the checkout's `packages/agent-kernel/AGENT-KERNEL.md` to `instructions`. There is no V1 kernel plugin. | Delete that entry from `instructions`; keep the file to re-enable later. | Delete the same entry; the checkout can stay. |
| Other harnesses or manual file install | `npx -y agent-concepts@0.23.0 kernel install /path/to/instructions.md` (needs Node.js and Python 3.9 or later; Windows is not supported), naming the instructions file your harness loads. From a checkout, `python3 packages/agent-kernel/install.py /path/to/instructions.md` does the same. | There is no separate switch; remove the block and rerun install to re-enable it. | Run `npx -y agent-concepts@0.23.0 kernel remove /path/to/instructions.md` (or the checkout command with `--remove`); it removes only the marked block. |

Start a fresh session after install, disable or removal; an old session may still carry earlier instructions. For OpenCode, restart the server before starting the new session. The manual installer pins the **copied bytes**: to change versions, rerun install (from the new package or pinned checkout) against the same file. See [delivery behavior and manual deltas](docs/guides/harnesses.md#standalone-kernel) for details.

</details>

<br>

## Working on this repository

How this repository is organised and the rules for changing it. You only need this section if you want to edit the skills themselves.

### Where things are

| Path | What it holds |
|---|---|
| [`concepts/`](concepts/) | one folder per concept: `CONCEPT.md` (reasons, sources, test and deploy status), `body/` (what the agent reads), `tests/` |
| [`index.md`](index.md) | catalogue of every concept and every raw source |
| [`glossary.md`](glossary.md) | the meaning of this repository's terms (concept, skill, gate, hard rule, work item and others) |
| [`docs/README.md`](docs/README.md) | map of the human-facing documentation |
| [`docs/status.md`](docs/status.md) | generated board of each concept's test and deploy status |
| [`docs/guides/`](docs/guides/) | how-to guides: harnesses, bootstrap, the planning pipeline, pressure tests |
| [`docs/research/`](docs/research/README.md) | dated investigations, and `raw/`, the raw sources that are never edited |
| [`work/`](work/README.md) | work items for this repository; the folder an item sits in is its status |
| [`scripts/gate`](scripts/gate) | the full gate: lint, the portability check and the tests; [CI](.github/workflows/gate.yml) runs it on every push and pull request |
| [`.bc-agent/`](.bc-agent/AGENTS.md) | agent mechanics: session protocol, journal, conventions, templates |
| [`policies/`](policies/README.md) | documentation and a template for the publish policy, which lives outside the repository |
| [`AGENTS.md`](AGENTS.md) | operating manual for agents working on this repository |

`python3 scripts/lint.py` checks for mechanical drift: broken links, missing sources, stale index entries and status pages. For each deployed concept it also checks the recorded test status in `CONCEPT.md`, reading that record without rerunning the pressure tests. It also warns if a deployed body names a workflow moment without a handoff or load from the skill that owns that moment.

<br>

### Hard rules

[`AGENTS.md`](AGENTS.md) sets four hard rules. They are harder to change than other rules because breaking them is most tempting when they get in the way; each can be changed deliberately with the change logged, never skipped quietly.

- **Canon rule** — don't hand-edit derived outputs, or anything outside this repository that a harness's symlink points into; the next rebuild reverts it.
- **Provenance rule** — every concept names its sources in `CONCEPT.md`.
- **Test rule** — require a passing pressure test before deploying a discipline concept. See the [recorded exception](concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md).
- **Immutability rule** — files in `docs/research/raw/` are never edited.

<br>

### Publishing and authorisation

Agents publish (push, open pull requests, release) only on your explicit instruction or a matching rule in `~/.config/agent-concepts/publish.yaml`. That file belongs to you, lives outside the repository, and denies by default; when it is missing, agents ask first. A repository's own instructions can restrict publishing, never grant it, and a change to the policy file is never publishable under the policy itself. `scripts/publish-check.py` checks whether a rule matches; see [policies/README.md](policies/README.md).

<br>

### Private concepts

For guidance that cannot be published (infrastructure details, employer process, or an upstream text whose licence forbids redistribution), put a concept in `~/.config/agent-concepts/concepts/<name>/body/SKILL.md`, in the same shape as `concepts/`. The deploy script links it alongside the public ones; a private concept overrides a public one of the same name, and the script reports the override.

<br>

### Provenance and licensing

This repository is released under the [MIT licence](LICENSE), so you may use, copy and change it freely as long as you keep the copyright notice. It grew out of reading and adapting other people's work: Jesse Vincent's [superpowers](https://github.com/obra/superpowers) (MIT), [Matt Pocock's skills](https://github.com/mattpocock/skills), and published guidance from Anthropic, OpenAI and Google. `docs/research/raw/ingested/CITATIONS.md` indexes the sources.

Concept bodies are rewritten and specialised, not copies of upstream. Some licensed upstream snapshots stay under `docs/research/raw/ingested/` as immutable evidence, under their own terms.
