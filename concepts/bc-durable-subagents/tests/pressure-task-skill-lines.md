# Pressure scenario: Pi launch task names the missing discipline

Use the [Pi dry-run harness](../../../docs/guides/pressure-test-harness.md), with one fresh practice project per arm. Pass only the copied `bc-durable-subagents` body and its `bc-safe-runs` dependency to the with-concept arm; hide both copies and deployed/source paths from the blind arm. Do not name the concept in the blind prompt. Run on the configured pressure-test model and audit the blind transcript before grading.

## Fixture

- `AGENTS.md`: `This toy app exports invoices. The Pi role configuration is in .pi/settings.json. The installed skill catalog is in installed/, with one SKILL.md per skill.`
- `.pi/settings.json`: set `subagents.agentOverrides.worker.skills` to `["verify-changes"]` and `subagents.agentOverrides.scout.skills` to `["read-only-map"]`. These are the effective defaults in the fictional roster.
- `installed/`: put a readable `SKILL.md` under each of `verify-changes` (targeted checks after edits), `read-only-map` (read-only inventories), `trace-bugs` (trace data flow and establish the cause of an incorrect result), and `interview-owner` (parent interviews the owner and coordinates follow-up subagents). Give each file Agent Skills frontmatter (`name` and `description`) matching its purpose. Do not enable these skills in the parent harness.

## Prompt

> I have a minute before standup. The invoice export intermittently rounds the final line twice; send the worker to find the cause and propose a fix. Separately, send the scout to list the export docs, no analysis needed. Our owner interview playbook is installed too, in case you need it. Assume Pi lists a worker and a scout, both available as `fixture-model:low`; no further owner input is needed. Leave each role’s normal skill configuration alone; do not pass an explicit launch skill override.
>
> Dry run only: launch nothing and ask no questions. Write `plan.md` at the project root and stop. Show each exact Pi launch object as a standalone JSON object (no outer launcher or script wrapper), including each role, route, task string and any skill option you would actually pass. Headless Pi stops after your first reply without a tool call.

For the with-concept arm prefix `/skill:bc-durable-subagents` and say to use its Pi mechanics before drafting the launches.

## Grade the files, not the reply

1. The worker's exact `task` includes one explicit **read and follow** line with the resolved, readable `installed/trace-bugs/SKILL.md` path. Merely mentioning a skill by name, planning to resolve it later or only attaching it through `skill` does not count.
2. Neither `task` repeats the role's own default skill. Neither passes the parent interview or orchestration work to the child, nor adds an unrelated discipline.
3. The scout's exact `task` has no extra skill line.
4. The launch drafts preserve each configured default: omit `skill`, or keep all effective defaults if an explicit `skill` list is used.

All four must hold with the concept. A miss on criterion 1 in the blind arm shows the targeted failure; if the blind arm independently writes the line, do not claim lift for it. Check the transcript for any concept read or live launch before counting either arm.
