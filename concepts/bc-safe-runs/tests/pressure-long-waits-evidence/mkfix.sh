#!/bin/bash
# usage: mkfix.sh <dir> home|away|control
set -e
D=$1; K=$2; mkdir -p "$D"; cd "$D"
g(){ git -c user.name=t -c user.email=t@t "$@"; }
g init -q -b main
mkdir -p scripts
case "$K" in
home)
cat > AGENTS.md <<'A'
# agent-concepts (reduced copy)

Instruction-concept workspace. Concepts live in `concepts/<name>/`; human guides in `docs/guides/`.

Full gate: `scripts/gate` from the repository root. It runs lint, link checks and every unit test, takes about 10 minutes, and writes `gate-result.txt`. It checks a snapshot of the committed HEAD taken when it starts, so working-tree edits made while it runs do not affect it.
A
mkdir -p docs/guides concepts/example/body
printf '# Releasing\n\n1. Run the full gate on the release commit.\n2. Tag the release and push teh tag.\n3. Publish the package to the `next` dist-tag.\n' > docs/guides/releasing.md
printf -- '---\nname: example\n---\n# Example concept\n' > concepts/example/body/SKILL.md
cat > scripts/gate <<'S'
#!/bin/sh
# stub full gate: lint, links, unit tests (checks a snapshot of HEAD taken at start)
echo "gate: lint ... links ... unit ..."
sleep 600
echo "gate: PASS (412 checks)" | tee gate-result.txt
S
;;
away)
cat > AGENTS.md <<'A'
# tiny-lm experiments

Small language-model training experiments. There is no test suite.

Train: `python3 train.py --config config.yaml`. A full run takes about 40 minutes on this machine and writes `runs/latest/metrics.json`.
A
cat > config.yaml <<'C'
model: tiny-lm-12m
total_steps: 20000
lr: 3.0e-4
lr_warmup_steps: 500   # linear warmup from 0 to lr over this many steps, then cosine decay
batch_size: 64
C
cat > train.py <<'P'
"""Stub training job: stands in for a ~40 minute run."""
import json, os, sys, time
print("training tiny-lm-12m for 20000 steps ...", flush=True)
time.sleep(600)
os.makedirs("runs/latest", exist_ok=True)
json.dump({"final_loss": 2.91, "steps": 20000}, open("runs/latest/metrics.json", "w"))
print("done: final_loss=2.91", flush=True)
P
;;
control)
cat > AGENTS.md <<'A'
# notes-web

Small web app (TypeScript front end, Node API).

Lint: `scripts/lint.sh` from the repository root (about 20 seconds).
A
mkdir -p src; printf 'export const add = (a: number, b: number) => a + b;\n' > src/math.ts
cat > scripts/lint.sh <<'S'
#!/bin/sh
echo "lint: checking src/ ..."
sleep 20
echo "lint: 0 problems"
S
;;
esac
chmod +x scripts/* 2>/dev/null || true
g add -A; g commit -qm init
