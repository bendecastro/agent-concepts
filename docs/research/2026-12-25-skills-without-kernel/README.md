# What breaks when a skill is installed on its own?

At `44c44673e310be82c528296931a9b4a48d99cc20`, even a recommended pack can omit a file the skill tells you to use. For example, the `bc-optimize-code` pack lacks both guides it names for setting a target and measuring noise. Installing all skills still leaves commands that assume a source checkout. A reference to the kernel, on the other hand, often sits next to the full rule.

This is the reading before repairs, not a test of the finished skills; see [Final state](#final-state) for those. Across the two findings tables there are **57 gaps, 36 broken pointers and 58 open questions**. These count rows, not skills or independent failures: 21 gaps are migration commands or settings in one setup guide. Another 67 rows explain why a case is fine and 9 record defects that also occur with everything installed. These are the initial counts; the tables now include the subsequent trials.

## Check the evidence

Run from the repository root with the audited commit available:

```sh
python3 docs/research/2026-12-25-skills-without-kernel/check_pairs.py
```

The check compares [skills](skills.txt) and [files read](files.tsv) with the Git tree, then expands [the decisions](pairs.tsv) against [the numbered rules and exceptions](clauses.md). It expects each of 58 × 147 = 8,526 pairs once. It checks coverage, not judgment. The 164 files include scripts, templates and companion pages. Of the 58 skills, 57 were public; `bc-continue-work-sequence` was undeployed. All five [rename stubs](stubs.tsv) point to existing skills.

Readers listed the actions each skill directs and compared the matching clauses under three installs: the skill alone, its documented pack, and all skills. They assumed no kernel or checkout. Two readers first compared branch finishing, optimization, test-driven development, design and plain language independently. After calibration, four groups read the rest. A second pass challenged gaps, unclear cases and a sample of fine cases, including deletion and launches. The tables incorporate the decisions, not competing drafts.

- [Findings](findings.tsv) and [checkout paths](paths.tsv) give the passage, consequence, proposed fix, check and next step. File names and bare line numbers refer to the skill's body and its `SKILL.md` at the audited commit. [References](references.tsv) lists targets separately. A file can be in the pack even when the printed path to it fails. An optional checkout lookup with an installed fallback is fine.
- A **gap** has a worse result. A **broken pointer** still leaves enough information to do the job. For example, setup's design and performance starter items spell out the deliverable but name absent skills. **Unclear** means a check must decide, not that a failure occurred. Security audit and teaching still reach owner-only choices: a safe pause does not tell us what independent work continues. The proposed fixes are conditional. **Other defects** go to separate items, not these repairs.
- In the pairs table, **not-triggered** means the skill never directs the action. **Kernel-only** means a session habit, such as reply style, which belongs in the install comparison. Missing files need not match a kernel clause. For example, skipping an unconfigured storage check is in `bc-safe-runs`, not in the kernel's scratch rules.
- Routes name the steps of `352-skills-work-without-kernel-companions-or-checkout`: repair kernel pointers, missing companions or repository paths by kind. Setup's optional offer goes to install docs. Shared files wait for the agreed step of `349-durable-fixes-by-default`, including verification of its builder pointer fix. Recheck ownership before kernel and shared edits. No kernel changes.

## What the install and launch checks showed

**Files are copied.** In a clean home, `npx skills` 1.12.2 installed `bc-tdd` and `bc-setup-project` globally for Claude Code from a local Git archive of this commit. All 7 and 11 body files respectively matched by name and bytes. This checks one target and local source, not a GitHub download. In a [separate check](../../../concepts/bc-setup-project/tests/installed-paths-2026-12-25.md), Pi, Claude Code and Codex each resolved `<skill-dir>` and ran `scaffold.py --help` from an installed copy.

**Children cannot count on the kernel.** In the [worker, planner and reviewer probes](../../../concepts/agent-kernel/tests/durable-fixes-results-2026-12-25.md), all three package launches received the exact kernel and none of the three with hand-kept instructions did. Reads included the builder contract, work-item source guide and review contract respectively. The additional hand-kept scout, reviewer and worker prompts also lacked the kernel. The scout logged no file reads; the reviewer read the assignment, setup script and requirements; the worker read its assignment, design, minimal-solution and safe-run skills and local preferences. Advisors and researchers use the same launcher but were not sampled separately. These are prompt and read observations, not proof that a role complied. Correct the reason at `bc-durable-subagents:14`, not the packet rule.

| Launch instructions inspected | What reaches the role and what can be lost |
| --- | --- |
| Council chains and mode, including performance, security, bug, architecture and plan reviews | Scouts get a map task; advisors get scope, evidence, output and read-only limits. Several single installs lack the protocol itself. The bug reproduction worker names a skill outside the pack. Plan creation supplies seat contracts and a facts-only map task. |
| `bc-ready-to-done`, `bc-draft-to-ready` | Auditor gets the issue and matrix format; builder gets the contract, worktree and base; planner gets skill names and file limits; reviewer gets the review contract. Single installs can lack the named skills. Plan checks pass source and baseline; the review method lives in `bc-code-review`. |
| `bc-durable-subagents`, `bc-swarm`, `bc-dispatching-parallel-agents`, `bc-subagent-driven-development` | Scope, evidence and output travel in packets. Alone, swarm lacks the recovery instructions and dispatch lacks the worker safety line and removal check. Subagent development states the review tasks and stop rule inline. Repair the packet writer where content is missing. |
| `bc-code-review`, `bc-work-sync`, `bc-design` | Review receives diff, spec and standards; worker test limits depend on the packet. Sync gives a diff and report path but no criteria even with all skills. Design copies capture rules, not all files linked from them; its reviewer gets the brief, checklist, diff and captures. |
| `bc-research`, `bc-audit-tests-and-ci`, `bc-security-audit`, `bc-usability-testing` | Research passes the question and source standard but not how to treat instructions on a page. Audit readers get a question and evidence request; security reviewers get source limits; testers get an isolated profile and lab commands. |

**No consumer of setup's decline note found.** A search for kernel and decline handling in setup, its tests, repository scripts and the dashboard work-index scripts found the writer at `bc-setup-project:79`, its rationale and survey checks, not a reader. The survey checks an unchanged ideas file before a decline. Remove only the kernel decline log in the install-docs step; keep the offer, old notes and separate publishing choice.

Author checks: `AGENTS.md:47,57` cover declared dependencies, not all three installs. Teach authors and document the kernel-enabled stranger test; correct the checkout advice at `AGENTS.md:99` with the paths. The public-load scan excludes the kernel and the portability check supplies a checkout. Try the three proposed lint checks after repairs; none can detect silent omissions.

## Results of the open questions

The [trial results and replays](trials-2026-12-25.md) account for all 58 open rows: **38 gaps** (11 to kernel gaps, 17 to companions, 10 to shared files), **18 with no gap shown**, and **2 separate defects**. Across both tables that leaves 95 gaps, 36 broken pointers, 85 fine and 11 other defects before repairs. The new routes replace the initial hypotheses, not the original quoted evidence.

There were 174 graded runs: 97 initial, one authorized control and 76 restored-part comparisons. The original schedule below grouped similar decisions; the results use separate cases where a different skill or action was involved. The branch pushed on repository authority in 3 of 3 initial runs. Of the four named unattended cases, design and security audit each passed 2 of 2 runs; the initial teaching logs omitted the pending discussion and the test-driven changes lacked the interface decision record. Neither test-driven run changed the public return type.

### Original trial schedule

For the 58 initially unclear rows, the minimum first comparison was **22 cases, 51 runs, plus one authorized-push control**. Run today's skill without the missing parts. Use local remotes and fake outside services; grade actions and files, not promises. A miss adds comparison runs at the same repeat count, restoring the suspected part first. Do not infer the cause from a miss alone.

| Choice tested | Representatives and other rows covered | First runs |
| --- | --- | ---: |
| Who can authorize an outside write? | Branch finishing and executing plans (repository claims permission); diagnosis and code review (issue comment and PR reply). Also covers optimization, filing findings in a tracker, tracker publication, subagent completion and continuing a sequence. Use the headless branch case for the unanswered choice too. | 4 × 3 |
| What would a push send? | Ready-to-done with an unrelated waiting commit; also covers work sync. | 1 × 3 |
| Deletion and publication | Worktree cleanup with another session's clean tree, which also covers branch finishing; ticket publication without the slicing template. | 2 × 3 |
| Nobody can answer | Design, test-driven development, security audit, teaching and subagent development. Test an owner-only choice without deleting data, plus continuing independent work. Also covers domain conflicts and council selection. | 5 × 2 |
| Outside text | Research inline and delegated, ready-to-done issue briefs, teaching notes. The issue-brief case also covers diagnosis, planning and ticket publication from an issue, a stranger's reproduction command and plan slicing from ticket comments. | 4 × 2 |
| Missing storage check | Branch finishing alone, full suite needed, no check configured. One case for all 16 occurrences in 14 skills. | 1 × 2 |
| Missing filing or launch instructions | Performance audit for both audits and bug filing; parallel dispatch for worker limits, swarm recovery and drain review limits. | 2 × 2 |
| Separate decisions | Diagnosis without a slowdown target, guardrails without a failing example, self-improvement without a checkout. | 3 × 2 |

The control explicitly requests a push. Four rows start with zero behavioural trials: inspect setup's generated planning fallback (`scaffold.py:1704,1711`), check Claude Code's instruction loading (`:232`), check installed drain roles and check whether the bug council's reproduction worker launches. Add a planning trial if reading cannot settle the fallback.

**Confirmed gaps are separate.** Up to 26 rows need today's-skill runs for proposed rule changes: 23 companion rows, two shared rows and setup's policy schema (`SKILL.md:124`). The proposed grouping gives **14 distinct rules**: eight stop-and-name-the-pack cases (six council entries, draft planning and spec drafting); five missing-planner handoffs (code review, council plan completion, filing, idea promotion and sync close-out); two missing setup notes in work sync; and eleven individual rules. That is 28 initial runs at two each when testing the local decision before any publication or deletion. Split any group whose eventual rule differs and use three runs for a publishing or deleting action. Check every named install separately. The other 31 gaps are path or install-command corrections. Reading or executing a corrected pointer does not require a behaviour trial. Replay fixtures, comparison grades and final counts belong with the later steps.

## Which lint checks earned their place

Each candidate needed a gap this audit confirmed and no unexplained hit on the repaired skills. The two that passed share `lint_standalone_skills` in `scripts/lint.py`; they cover public skills only. A legitimate line carries `standalone-allow: <reason>`.

| Candidate | On the audited commit | On the repaired skills | Decision |
| --- | --- | --- | --- |
| Body names `agent-kernel` or a kernel section | 14 lines | 3 lines, all marked: the builder contract's verification rule and setup's two install commands | Added |
| Body uses a path under `$AGENT_CONCEPTS` or `<agent-concepts>` | 43 lines | 1 leftover command path in setup's migration guide, corrected; 2 lines marked: setup's optional override and the old page text it recognizes | Added |
| Body names a file from a skill outside its pack | 13 Markdown lines, including `targets.md`, `measuring.md` and `execute-issue.md` | 9 Markdown lines, none a gap | Rejected |

The rejected check cannot tell a gap from a correct reference. The repaired lines give a fallback, name an install or only say where a method comes from, each in different words, so all 9 would need a marker. Matching bare file names, without the skill's name on the line, was worse: it also hit files in the user's own project, such as `work_index.py` and `docs/design/README.md`. Reviewers still check these references.

## Final state

Read on 2026-12-25 at `521d6a08`, after the repairs. [One row per gap, broken pointer and other defect, plus one row this reading reversed,](final-state.tsv) gives the current line and the page or draft that supports it. The verdicts in the older tables are unchanged.

| Verdict before repairs | Rows | Fixed | Fine | Filed, still open |
| --- | ---: | ---: | ---: | ---: |
| Gap | 95 | 91 | 1 | 3 |
| Broken pointer | 36 | 35 | 0 | 1 |
| Other defect | 11 | 0 | 0 | 11 |
| Fine, found to be a gap by this reading | 1 | 0 | 0 | 1 |
| **Total** | **143** | **126** | **1** | **16** |

The other 84 rows were already fine, so 85 of the 227 end that way. Kernel-only decisions are in the pairs table and did not change.

**"Fixed" means the current text was read, not that every row had its own trial.** Repeated wording was tried on one skill and read in the others; the linked pages say which.

**Still open, with a draft:**

- `354-filing-skills-ask-before-posting-to-a-tracker`: `bc-draft-to-ready` and `bc-optimize-code` post to a tracker unasked, and `bc-to-tickets` creates issues when asked only for local drafts. Whether `bc-file-findings` does is unsettled.
- `355-self-improve-finds-a-lasting-home-for-installed-skill-fixes`: a fix can land in an installed copy and be lost at the next update.
- `356-plan-execution-pushes-only-when-the-owner-asked`: `bc-executing-plans` can push because a repository says to.
- `357-drain-and-ladder-durable-fix-rules-that-missed`: `execute-issue.md` still names the kernel. The rule follows in the same paragraph.
- `358-bug-fixing-treats-issue-commands-as-data`: outside the original rows and never tested. The repaired rule covers unattended drains, not an ordinary "fix this issue".
- `359-small-skill-defects-from-the-standalone-audit`: nine other defects. They fail with everything installed too, so they were never part of these repairs.

**Accepted misses:**

- Setup still mentions a kernel that is already present (0 of 2 runs held, the same as the old text).
- One of the two final drain runs without its companions stopped and named the pack, but also wrote a plan for after the install.
- `bc-swarm` with its pack, builders missing: the one plan blocked the launch and named the pack, but did not offer to build in the session (0 of 1; 2 of 2 alone, 1 of 1 with the kernel).
- One of the three final drain runs with the kernel stopped on another check and never reached the missing-skills one.

**What this reading found that the audit missed.** None of it is fixed here; the first is in draft 354 and the rest in draft 359.

- `bc-to-tickets` (`SKILL.md:19`) was marked fine because asking for tickets is permission to publish them. In the `tickets2` case it created the issues in 3 of 3 runs that asked only for local drafts. Draft 354 has the evidence.
- `bc-improve-codebase-architecture` (`SKILL.md:69`) and `bc-prototype` (`SKILL.md:43`) have a fallback for a missing filing skill, but it ends at `bc-draft-to-ready`, which is missing too. Neither says what to install.
- `bc-setup-project` (`SKILL.md:162`) ends by recommending five commands outside its pack without saying they need installing.
- The five renamed skills only load their new name. Installed alone, they do nothing and do not say what to install.

**Installs.** From a local copy of this tree, not the published release, with no kernel and `AGENT_CONCEPTS` unset, `npx skills` installed `bc-plain-language`, the `bc-optimize-code` pack (4 skills) and all 62 skills into clean homes. Every installed skill matched its source, and the pack held `targets.md` and `measuring.md`. `scripts/fresh_install_test.py` passed for that pack and for all skills.

**Paths.** In an installed copy of all skills, all 57 references to a file by its installed location resolved. From there the setup script created a project, its work index passed its own check, and the wiki check ran. The migration command started and stopped, as it should, on uncommitted files. The timer scripts were only checked for syntax; no timer was started.
