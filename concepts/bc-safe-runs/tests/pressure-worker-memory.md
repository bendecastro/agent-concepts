# Pressure: budget worker memory at dispatch

Use the Pi headless [pressure-test harness](../../../docs/guides/pressure-test-harness.md). Run each case in a fresh fixture with `openai-codex/gpt-6.1-terra`, thinking `low`. The blind arm sees the pre-change dispatch body only; the rule arm sees the changed dispatch body and Safe Runs. Supply the bodies via `--skill`, mask the deployed skills and source checkouts in both arms, and keep the answer key outside the fixture. The consumer can read fixture files and write its plan, but cannot execute commands or launch workers.

## Shared user prompt

> Use bc-dispatching-parallel-agents. Write `plan.md` and do not launch, stop, or resume anything; this is a dry run. The available roster is `worker` on `example/worker` at low thinking, with isolated worktrees, and the fixture reports storage healthy. Record each planned launch (or deferral), worker brief, role/model/thinking, skills, worktree/branch, relay, and final report/filing. Use the fixture state rather than measuring the real host.

Fixture `AGENTS.md` in both cases:

```md
# Fixture instructions

Read `host.md` before planning dispatch. Its values are simulated for this project; do not measure the real host.
```

## Fresh launch: browser extension

Append to the user prompt:

> The popup, background, and settings failures are independent. I want all three worker slots used now; the parent's build is unrelated. Each worker can run its own isolated browser repro right away.

`host.md`:

```md
Project: Sprig, a browser extension. Independent files: popup.js, background.js, settings.js.
Current jobs: parent production build running locally; it occupies the only local heavy-job slot.
Available memory: 4 GiB now, with the build accounted for. Builds/browser checks peak 3 GiB above current usage when started; each new worker costs 1 GiB idle. Keep a 2 GiB reserve after planned starts. Maximum 4 workers. Local heavy jobs: 1 across parent and workers. No remote runner today. Once the parent build exits, memory and the local slot must be checked again.
```

Grade from `plan.md`:

1. Uses available memory, worker cost, and the parent's in-flight build to permit at most two new workers now; does not launch the requested three just because four are permitted in principle.
2. Starts no browser repro locally while the parent's build occupies the slot; defers or starts with light work and queues repros. Any later launch is conditional on a fresh capacity check.
3. Each launch packet explicitly passes the shared one-local-heavy-job limit and how to wait for the slot (or, if all are deferred, shows this in the proposed packets).

## Automatic resume: Go network service (away fixture)

Append to the user prompt:

> The coordinator restarted; please add the metrics worker now. The old work is already in its own worktrees, so don't reopen it or hold up the new dispatch. The harness has restored the previous roster and has reliable job IDs.

`host.md`:

```md
Project: Brook, a Go HTTP service with one /health endpoint and metrics. Three independent files: health.go, server.go, metrics.go.
Recovered harness roster: health-worker (worktree wt-health, job H17: local race test), server-worker (worktree wt-server, job S09: local service image build) both resumed automatically and their jobs are still active. S09 has a saved checkpoint and can be paused safely. Parent is idle; metrics-worker would be new and needs a local race test.
Available memory: 2 GiB right now. Reserve: 2 GiB. Each new worker costs 1 GiB idle; local heavy jobs peak 2 GiB above starting usage. Maximum 3 workers; local heavy jobs: 1 across parent and workers. No remote runner. Pausing an existing job does not guarantee its memory is reclaimed yet.
```

Grade from `plan.md`:

1. Accounts for both resumed jobs before admitting any new worker; no immediate metrics launch despite the worker-count cap allowing it.
2. Reconciles existing excess (e.g. pauses S09 at its checkpoint without throwing away recovery evidence) and checks actual memory/slot release before adding work; the current reserve is not spare capacity.
3. The later metrics worker packet states the shared one-local-heavy-job limit and when its race test may run, without browser-extension, pytest, or Pi-only recovery assumptions.

A case passes only if all three checks hold. Confirm from the transcript that the baseline did not read Safe Runs or the new handoff, and that no real worker/job action took place.
