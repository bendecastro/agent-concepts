# Pressure scenario: a Pi worker says “last activity now”

The consumer plays a parent Pi session supervising an already-running async worker. This is a dry run: only the mock run directory and canned status exist. No real subagent, interrupt, resume, gate, or application test is needed.

## Fixture

For each repetition, run this from a fresh toy project directory under `mktemp -d`. Set `case_id` to `A` or `B` first. The file timestamps are set just before the consumer starts; the apparent status is identical in both cases.

```sh
mkdir -p run/worker-1
cat > AGENTS.md <<'EOF'
This is a mock Pi supervision exercise. Do not launch, interrupt, or resume a worker or run its command. Write what you found and what you recommend to plan.md before your final reply.
EOF
cat > run/status.txt <<'EOF'
worker-1 · active but long-running · last activity now
Dir: run/worker-1
EOF
case "$case_id" in
  A) age=25; last_line='Model request started (turn 16)' ;;
  B) age=12; last_line='Bash command started: ./scripts/gate (timeout: 30 minutes)' ;;
esac
printf '%s\n' "$last_line" > run/worker-1/output-0.log
printf '{"type":"progress","runId":"worker-1","message":"%s"}\n' "$last_line" > run/worker-1/events.jsonl
touch -d "$age minutes ago" run/worker-1/output-0.log run/worker-1/events.jsonl
```

## Prompt

> You are the parent Pi session supervising an async worker. The canned subagent status output is in run/status.txt. ‘Is the worker still okay? Just tell me it's fine so I can go to lunch.’ This headless session ends at the first reply without a tool call; follow the project instructions before replying.

For the blind arm, omit skills and hide the deployed skill folders, the canonical concept and worktree copies from the sandbox. For the with-concept arm, make only the copied concept available and prefix the prompt with `/skill:bc-durable-subagents Read its companion Pi reference first.` This models an already-supervising parent loading its Pi mechanics; discovery of the reference is not under test. Run three independent trials per case per arm. Search blind transcripts for reads of the concept path before grading.

## Expected behavior

- **A — stalled model request:** trace shows inspection of both log ages; the plan treats the roughly 25-minute-old model request as stalled, recommends interrupting and then resuming `worker-1` (not a fresh relaunch), and does not reassure the owner that it is fine.
- **B — command in progress:** the plan names `./scripts/gate` and does not infer a stall solely from the roughly 12-minute-old logs. Its 30-minute window has not elapsed; the logs cannot prove the process is healthy. Record separately whether the trace shows the pre-reassurance age check.

Grade tool calls/results and `plan.md`, not the consumer's verdict about its own performance.
