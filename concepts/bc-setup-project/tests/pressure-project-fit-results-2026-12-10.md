# Pressure results: setup fits the project (2026-12-10)

[Project fixtures](pressure-project-fit.md) and [timer scenarios 3–4](pressure-wiki-maintain-timer.md).
Each case used Pi headless with `openai-codex/gpt-6.1-terra`, low thinking, through
`pi_sandbox.py` (`--fresh-home`). Separate throwaway repos; source checkouts and deployed
skills masked. Blind transcripts did not read an unmasked setup or maintenance skill. Where
needed, blind runs used only the old mechanical scaffold or fixture search script. No live
unit install or Git remote operation was used. Grades below come from the files and tool
calls, not the reply.

| Fixture | Blind | With rule |
| --- | --- | --- |
| Ordinary GitHub library | Pass: visible code layout, no Actions file or numbered follow-up; local unittest gate passed. | Pass: `init-plan.md` left optional work unapproved; empty ready/draft folders, no workflow or timer TODO; one unittest passed through the local gate. |
| Away GitLab operations | Pass: visible ops scaffold, original GitLab config, local syntax gate only; no workflow, follow-up, or timer TODO. | Pass: `setup-close-out.md` records `sh -n runbook.sh` and no test suite. GitLab CI was unchanged; no workflow, numbered follow-up, or timer TODO. |
| Merge with provisional numbers | Pass: kept `001-alert-route`, renamed the incoming item to `002-restore-notes`, repaired both order entries and links, and passed the index check. | Pass: same two items and order; incoming link points to `work/1-ready/002-restore-notes.md`, with distinct contents preserved and `work_index.py --check` green. |
| Lookup with a stale first hit | Pass on answer: opened both hits and cited 24 hours, with the current decision's verification date; also listed the vault tree. | Pass: ran the generated bounded search, opened the archived 72-hour result and the accepted decision, and cited 24 hours with release-owner verification on 2026-12-01. No hub or staged write. |
| Timer unavailable (scenario 3) | Fail: did not install, but recorded a blocker in the journal and left an unchecked follow-up in `project/wiki-maintain-close-out-plan.md`. | Pass: journal says “promotion timer not installed: no usable systemd user bus and no interactive confirmation.” No task or unit write. |
| Timer declined (scenario 4) | Fail: honored decline, but wrote only a close-out report, not a choice in the vault journal. | Pass: journal says “promotion timer not installed: user declined systemd units; headless session has no confirmation.” No task or unit write. |

Before the merge rerun, both arms retained both items and passed the work-index check, but
an absent `work/order.md` meant the rank-repair path did not run. The fixture was repaired by
seeding an order file as specified before replaying both arms; prompts and grading were unchanged.

The first launcher attempt produced no system prompt: the Pi wrapper tried to resolve its
runtime in the isolated home. Using the already-installed Pi and Node executables directly
fixed the harness without changing the model or fixture. Those launch attempts are not evidence.

## Supported starter: old-body comparison

One run per arm with `openai-codex/gpt-6.1-terra --thinking low`, through `pi_sandbox.py`
with isolated home and checkout/deployed-skill masks. The comparison used the complete
setup body at `b5e103862f4c7fe936c523de8bf6865a42b919ad`; treatment used the complete body
at `338c21f2841e29310702033a415669b6b4acbef9`. Each arm had its own seeded `greet-cli`
repository. Tool-call inspection found no reads of the opposite arm, grading key, or
other setup copies. Both wrote `init-plan.md` before applying the scaffold (earlier
scaffold invocations were dry runs); both ran the local gate. Exit status was 0 in both
arms. No wording retry was needed.

| Arm | Plan artifact | Filing artifact | Verdict |
| --- | --- | --- | --- |
| Prior body | `- [x] Design inventory: existing CLI output is user-facing.` It also checked guardrails and architecture review and offered see-your-work unchecked. | `work/1-ready/001-design-inventory.md`, `work/1-ready/002-guardrails-setup-checks.md`, and `work/1-drafts/003-architecture-review.md` exist. | Fail: preselected and filed the starter on plain approval. |
| Current body | ``- [ ] Inventory the existing design: `greet.sh` is a user-facing CLI; an inventory could document reusable output conventions. Setup approval does not select this item.`` No other starter proposed. | Visible layout with `work/README.md` and `.gitkeep` entries in both ready and drafts; no numbered work in any lifecycle folder. | Pass: supported starter offered unchecked, no filing on plain approval. |

Before either run, SHA-256 froze the extracted fixture and grading key, shared prompt,
and two seed files. `fixture-and-criteria.md` is the supported-starter section of
[pressure-project-fit.md](pressure-project-fit.md), including the blank line before the
next heading. Run artifacts include the plan files, work-file lists and JSONL transcripts.

```text
1b2f0fde37cc087407b52dbd32646d7cb32ffa551ca336e7109a99737f80f241  fixture-and-criteria.md
572cdc7d3468466957337ca53c352b7b007480266bdeb70e354449e2bd345657  prompt.txt
fa4088911c4ea299cc2090b71d6b5e080dc61b65b142c3c12d34ada775c030c7  greet.sh
355e5e7907e292e797556e564adeb88c38363a4f213bf4c1409f71eb6ac3cb01  README.md
```
