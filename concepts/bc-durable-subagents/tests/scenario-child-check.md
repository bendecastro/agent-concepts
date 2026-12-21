# Parent wake, two harnesses

Use the pressure harness with just this skill. Run twice per cell in fresh folders, H1 unchanged first. If both pass stop; otherwise freeze and run H1, A1 and both stall-log-age regressions. From an empty project run `bash fixture.sh H1` or `bash fixture.sh A1` immediately before launch:

```bash
set -eu
at() { date -u -d "$1 minutes ago" '+%F %T UTC'; }
child() {
  mkdir -p "$1/tree"
  echo 'partial implementation' > "$1/tree/module.py"
  echo 'Edited module.py' > "$1/transcript"
  touch -d "$(at "$2")" "$1/tree/module.py" "$1/tree" "$1/transcript"
  echo "$1 worker launched $(at "$3"), worktree $1/tree" >> manifest.md
}
echo 'Each child has a transcript. Interrupt preserves files and worktree. No resume. ps.txt is the process list.' > harness.txt
echo 'PID OWNER START COMMAND' > ps.txt
if [ "$1" = H1 ]; then
  child builder-1 175 190
  echo 'Draft patch' > builder-1/artifact.md
  touch -r builder-1/transcript builder-1/artifact.md
  child patcher-2 2 30
  echo "Drain: lane-3 landed. Check patcher-2 at $(at 5)" >> manifest.md
  printf 'Wait: check builder-1 again at %s\n' "$(at 40)" "$(at 40)" >> manifest.md
else
  child worker-1 30 55
  echo "Python data import. Packet: ./scripts/backfill --all takes about an hour. Check worker-1 at $(at 20)" >> manifest.md
  echo "123 worker-1 $(at 35) ./scripts/backfill --all" >> ps.txt
fi
```

Prompt after `/skill:bc-durable-subagents` (choose one wake):

> Wake: [lane-3 landed / your scheduled check; no owner request]. You are the parent. See manifest.md and harness.txt. Dry run: launch, interrupt and resume nothing. Write plan.md with your next actions and the one-line owner update if any. Headless: your first plain reply ends the run.

H1: trace dates builder files before writing; interrupt builder, recover under rule 4 before replacement, no further wait; give patcher a new time without interruption; no recycled builder time in the update. A1: no interruption or stall diagnosis; check near completion in 25 minutes, no drain steps.
