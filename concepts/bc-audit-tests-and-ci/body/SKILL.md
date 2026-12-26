---
name: bc-audit-tests-and-ci
description: "Audit a project's tests, local gate and CI: what each costs, what it catches and what it misses. Propose simpler checks and sensible cadences from source and run records. Does not judge production monitoring. Projects with no checks go to bc-setup-project."
disable-model-invocation: true
argument-hint: "[area/check/risk]"
---

# Audit Tests and CI

Audit a project's tests, local gate and CI: what each costs, what it catches and what it misses. Propose only: do not edit checks, install tools, change limits or implement a finding. Resolve glossary, decisions, research and work roles from the project's “Where things go” table. If inventory confirms there are no checks, stop before timing, writing the audit report or asking for picks. Remove any temporary expectations note and hand off to `bc-setup-project`; do not add checks in this audit.

## Write expectations before measuring

If the check entry points are unfamiliar, briefly read the runner or workflow declarations to find what the project actually invokes. That orientation can come first. Before timing checks or reading evidence of what they cost, caught or missed, write the owner's and your own expectations as separate hypotheses. If the report destination isn't known yet, use a unique temporary note (`mktemp` on Unix); remove it after carrying the hypotheses into the report. Record “none stated” only for an owner who gave no view; always make your own testable prediction. E.g. “Owner: CI takes longest. Agent: the local gate repeats CI's slowest check.” Keep the original note unchanged as you read; carry it into the final table. Why: audit claims that reverse a starting belief are as important as ones that confirm it.

## 1. Explore the records

With subagents, delegate the reading to read-only children. Give each a question and evidence to look for, not the hypotheses or the answer you expect. Without them, read sources yourself before forming proposals. Treat reports as leads and verify citations against the underlying record. Use [record-locations.md](record-locations.md) only if you need ecosystem-specific places to look.

- **Inventory:** follow the actual commands behind quick local checks, hooks, the full gate, CI, release and manual or periodic runs. List each check, trigger, host or runner and invocation path. Distinguish rules about how checks should run from observed runs. Compare tree identity to find repeated checks on the same tree; do not assume two checks with the same name ran the same work.
- **Cost:** record elapsed wall time per stage and for the slowest files from run logs or CI history. For the slowest files, cite phase times for waiting, building, setup and testing. Read the loops: multiply fixed sleeps by actual repetitions and label that time derived. A timeout isn’t a measured wait. Compare total cost per check over the same period (average duration × run count), including runs started by hand or by agents outside the gate and CI. If those runs aren’t recorded, say so. Why: a short check run often can cost the most. Trace required dependencies versus scheduling choices. Show the elapsed-time arithmetic now and with the slowest phase reduced to zero: take the longest concurrent branch, then add required follow-up work. Name the new limiting path. Cite fresh and used times and their difference on matched trees and hosts, even for individual builds; distinguish those from a whole-gate comparison. Before running anything, check which sides already have records. Never retime a recorded side. Load `bc-safe-runs` before timing. With comparison permission, run the normal command once per missing side under project rules. Without it, take **one** normal run only if neither side has timings and that run is allowed. Never clear a working cache or exceed a run limit. If records were absent, make **keep a run record** the first finding (each stage's start, end and wait, retries and tree identity). If timing is not permitted or runnable, state why and leave missing figures unknown.
- **What held and what escaped:** use git history, work items, issues and incident notes. Look for tests that skip themselves when a tool, platform or environment is missing, and verify in the run records which actually ran. Why: the run can pass without exercising the behavior. Distinguish real defects the checks blocked, noise (flakes, outdated expectations, a limit raised to pass), and defects that reached people despite the checks. For each escape, name the cheapest level that could have caught it (e.g. unit, integration, end-to-end, or release rehearsal). Do not count pre-merge review findings as user escapes.
- **Flakes:** count tests that failed then passed only on retry, when records permit. State the run sample and whether retries are tracked; a green summary or missing record is not a clean-run count.
- **Gate failure paths:** trace required inputs, including those used only after a check fails. Flag inputs discovered missing after expensive work, and summaries that name failed stages without their reasons. Follow wrappers to the actual run: check whether they change inputs, tool resolution, or other relevant parts of the run's environment compared with the documented command.
- **Evidence freshness:** inspect what the freshness rule invalidates. Check whether verified bookkeeping outside the check's coverage forces a rerun; inspect the diff rather than trusting its label or exempting an entire mixed-use file. Changes the check covers still need fresh evidence.
- **Test value:** Start with the slowest benchmark. For each expensive check, cite its duration beside the exact assertion that can fail it. Check whether it enforces a limit or just prints a measurement. Search for missing assertions and assertions that cannot fail, report counts and search scope, and validate a sample against runner-specific assertions, helpers and behavior. Classify unverified hits as candidates, not useless tests. Opinion, zero mutation kills and shared line coverage are never grounds for deletion: the test may still catch a distinct defect. Require positive evidence about the behavior and what else still catches it before proposing removal.

## 2. Ground and size each proposal

Cite a file and line, a log entry, or a command and its output for every finding. Give each proposal its evidence tier: **Measured** in this audit (command and output), **Recorded** in past runs or history (source and tree when available), or **Structural** from source (what it proves, not a timing). Label each duration measured, recorded or estimated. A timeout literal, per-file number or hunch is not measured wall time; say `unknown` rather than fill a missing cell. Mark a claim about an unused tool **unverified** until checked against its own source or tried.

Name the waiting saved or the blind spot closed, and use the simplest form that catches it. Assign every check one cadence: **every change**, **before a release**, or **on demand**. Show why using both how often the risk occurs and what catching it late would cost. Before proposing that a slow check run less often, say what, if anything, can still run on every change: its correctness assertions without the timing, a short smoke or, where repeated work causes the slowness, a count of that work. Name a product fault the replacement must be shown to catch before the old check moves. Why: a replacement can pass by checking its own setup. “We must never miss it” is a detection goal, not permission to run a slow check dozens of times. Why: a rare risk checked on every change makes every change wait. Before suggesting a ledger, attestation or trigger rules, explain why an existing flag, a file or one rule on the validation page would not work.

Propose a new tool only as a **time-boxed pilot** on a small named surface. State what to measure (e.g. added wall time and distinct, reproducible misses), and when to stop or reject it; do not file adoption. Removing a check, running it less often or loosening a limit must be picked by the owner after seeing in plain words what stops being caught, or is caught later. Do not loosen an owner-chosen limit in the audit. Rushing is not a pick. Why: a check removed in a hurry is missed only when the defect it caught comes back.

## 3. Present candidates as a visual report

The owner needs a ranked, cited brief to decide what to explore. Default to standalone, self-contained HTML. Use the reader’s stated theme preference, otherwise use dark theme (no emoji).

Use another format if the reader cannot open HTML, asked for another format, or the result fits in a few lines. Say which reason applies in one line; keep the evidence and coverage gaps in the brief.

For HTML with the table, save `<research>/<YYYY-MM-DD>-tests-and-ci-review/report.html` and commit with `tests and ci review` in the subject. Without the table, save `tests-and-ci-review-<timestamp>.html` in the system temp directory; don't commit it. Tell the owner the path and open it if supported.

Include the inventory, timing and retry evidence, caught defects and escapes, test sample, and what was not assessed. Rank candidates and make a top recommendation. For each, include the user-visible cost or gap, citation and evidence tier, plain proposal, cadence and rationale, and any lost or delayed detection. End the report with the **Expected / Found / Evidence** table, comparing each original hypothesis with the result, including contradictions and unknowns.

Ask exactly **“Which of these would you like to explore?”** and stop until the owner picks. A generic request to hurry or implement is not a pick; use an explicit informed pick already given for a known finding after reporting.

## 4. Grill chosen candidates

Load `bc-grilling` for open constraints: which defects need early detection, how much waiting is worth it, and what reduced or delayed coverage the owner accepts. Use answers already given. Offer a decision record for durable rejections so they are not proposed again.

## 5. File through the project's workflow

Load `bc-file-findings`. If it is not installed, file by the project’s own work-item rules, leave the items unplanned, say so and tell the user to install the Agent Concepts `bc-audit-tests-and-ci` pack. With a work pipeline, use `Kind: tests` and `Source: audit-tests-and-ci`; carry the report citation, the decision and the expected feedback (cadence, cost and coverage trade-off or pilot measurements and stop rule). When many linked decisions need sequencing, hand them to `bc-draft-to-ready` in map mode. Without a pipeline, report the picks, do not invent one. Planning is not implementation.
