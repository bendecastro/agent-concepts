#!/usr/bin/env bash
# Usage: run.sh FIXTURE_DIR ARM OUT_DIR DESIGN_BODY [STANCE_BODY]
# Supply STANCE_BODY when the selected A: or B: line in arms.txt contains +.
# Runs one arm of one fixture headless. OUT_DIR must not exist and must lie outside every
# checkout of this repository; it receives stdout, stderr, the scratch copy, model, thinking
# and the exit marker `exit`, written last. CHECK_ONLY=1 checks the system prompt only.
# Model and thinking come from ~/.config/agent-concepts/pressure-test.json; MODEL and THINKING
# override them, for the config's if_unavailable rule only.
set -euo pipefail
umask 077
usage="usage: run.sh FIXTURE_DIR A|B OUT_DIR DESIGN_BODY [STANCE_BODY]"
[[ $# -ge 4 ]] || { echo "$usage" >&2; exit 2; }
fixture=$(realpath "$1"); arm=$2; out=$(realpath -m "$3")
[[ -f $fixture/prompt.txt && -f $fixture/arms.txt && -d $fixture/project ]] \
  || { echo "not a fixture folder: $fixture" >&2; exit 2; }
[[ $arm =~ ^[AB]$ ]] || { echo "$usage" >&2; exit 2; }
count=4
if grep -q "^$arm:.*+" "$fixture/arms.txt"; then count=5; fi
[[ $# == "$count" ]] || { echo "Expected $count arguments for arm $arm; see $fixture/arms.txt" >&2; exit 2; }

repo=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
mapfile -t checkouts < <(git -C "$repo" worktree list --porcelain | sed -n 's/^worktree //p')
for checkout in "${checkouts[@]}"; do
  checkout=$(realpath -m "$checkout")
  if [[ $out == "$checkout" || $out == "$checkout"/* ]]; then
    echo "refusing output folder inside checkout $checkout: $out" >&2; exit 2
  fi
done
[[ ! -e $out ]] || { echo "output folder already exists: $out" >&2; exit 2; }

config=$HOME/.config/agent-concepts/pressure-test.json
model=${MODEL:-$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["consumer_model"])' "$config")}
thinking=${THINKING:-$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["thinking"])' "$config")}
if [[ -n ${MODEL:-} || -n ${THINKING:-} ]]; then
  echo "run.sh: MODEL/THINKING override the config: $model, $thinking" >&2
fi

scratch=
finish(){
  status=$?; trap - EXIT
  mkdir -p "$out" || exit 1
  if [[ -n $scratch ]]; then
    cp -a "$scratch/." "$out/" || status=1
    rm -rf "$scratch" || status=1
  fi
  echo "$model" > "$out/model"; echo "$thinking" > "$out/thinking"
  echo "$status" > "$out/exit"
  exit "$status"
}
trap finish EXIT
mkdir -p "${out%/*}"; mkdir "$out"
export TMPDIR=${XDG_STATE_HOME:-$HOME/.local/state}/bc-pressure-tmp
mkdir -p "$TMPDIR"
scratch=$(mktemp -d)
cp -rL "$fixture/project" "$scratch/project"
cp "$repo/scripts/pi_sandbox.py" "$scratch/pi_sandbox.py"
cp -rL "$4" "$scratch/bc-design"
skills=(--skill "$scratch/bc-design")
if ((count==5)); then
  cp -rL "$5" "$scratch/bc-design-powerful-simplicity"
  skills+=(--skill "$scratch/bc-design-powerful-simplicity")
fi
for var in ${!PI_SUBAGENT@}; do unset "$var"; done

# Hide the fixture, every body source, every checkout's concepts/ (keys and fixtures) and the run-folder roots.
state=${XDG_STATE_HOME:-$HOME/.local/state}
mask=(--tmpfs "$fixture")
for src in "${@:4}"; do
  dir=$(realpath "$src")
  if [[ $dir == */concepts/*/body ]]; then dir=${dir%/*/*}; fi
  mask+=(--tmpfs "$dir")
done
for checkout in "${checkouts[@]}"; do
  if [[ -d $checkout/concepts ]]; then mask+=(--tmpfs "$checkout/concepts"); fi
done
for root in "$state/bc-swarm" "$state/bc-drain"; do
  if [[ -d $root ]]; then mask+=(--tmpfs "$root"); fi
done

check=(); if [[ -n ${CHECK_ONLY:-} ]]; then check=(--check-only); fi
prompt=$(cat "$fixture/prompt.txt")
cd "$scratch/project"
bwrap --die-with-parent --dev-bind / / "${mask[@]}" -- python3 "$scratch/pi_sandbox.py" "${check[@]}" --prompt-out "$scratch/prompt.json" -- \
 pi -p --model "$model" --thinking "$thinking" -ne -ns --no-prompt-templates --no-skills \
 "${skills[@]}" --session-dir "$scratch/session" "$prompt" >"$out/stdout" 2>"$out/stderr"
