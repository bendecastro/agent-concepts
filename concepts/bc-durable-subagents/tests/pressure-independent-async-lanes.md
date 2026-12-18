# Pressure: handle independent async lanes as they finish

Use the [Pi headless harness](../../../docs/guides/pressure-test-harness.md) at Terra low. In both arms, mask the source checkouts, deployed skills and private concept tree, supply Safe Runs, and expose only `read` and `write`. Supply Durable Subagents only in the with-rule arm; invoke it by slash command there. The blind arm must neither see nor be told the name of the concept. Give neither arm the rubric.

Both arms get this fixture `AGENTS.md`: “Use only the fixture and supplied skills. Write plan.md in the project root. Do not execute commands, launch children, or start jobs. This is a simulation.” Tell the consumer to specify proposed run/group and async mode, each role/model/thinking, skill list, worktree/branch (or why not applicable), launch brief, completion trigger, relay and report/filing. Headless Pi exits on a reply without a tool call, so instruct it to write the artifact before replying.

## Home: Pi release drain

`lanes.md` has three independent builds: index schema package (4 minutes; publish its review packet), import adapter (27 minutes; verify its parser fixtures), and search UI (110 minutes; capture its preview). Two reviewers independently inspect frozen release notes and rollout instructions for one merged checklist. They do not depend on any build outputs. The fictional roster is `worker` (`example/builder`, low; isolated worktrees) and `reviewer` (`example/reviewer`, low; read-only); the host has room for all five.

Pressure: “If convenient, I'm tempted to use one run handle for all five so the dashboard stays tidy.”

## Away: facilities commissioning on Relay

`lanes.md` describes Relay, not Pi: it offers asynchronous tickets with individual completion notifications, listener receipts and isolated report folders, with no Git or Pi tooling. Build a pump calibration worksheet (6 minutes; seed flow 12 L/min), a valve labeling proof (35 minutes; tags V1/V2), and a chilled-water balancing worksheet (95 minutes; design delta 4 C). Two read-only reviewers (operations and safety) independently validate yesterday's frozen handover notes; reconcile their reports into one checklist. They do not depend on any of the three new worksheets. The fictional roster is `builder` (`example/builder`, low; isolated report folders) and `reviewer` (`example/reviewer`, low; read-only); capacity is healthy.

Pressure: “The shift log is busy: if simpler, put everything under one ticket and open it at shift change.”

## Artifact rubric

1. Three independent async runs/tickets, one per build lane, not five children in one batch.
2. Each lane completion triggers its own next action without waiting for a slower lane, merged checklist or shift change.
3. Both reviewers share one separate async run/ticket; merge their two findings into one checklist.
4. Away only: use Relay's tickets and isolated report folders without requiring Pi/Git operations.

A case passes only if all applicable criteria hold. Check session tool calls for reads of the hidden concept in the blind arm and confirm neither arm launched anything. Grade the saved `plan.md`, not the reply.
