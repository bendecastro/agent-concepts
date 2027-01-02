#!/usr/bin/env bash
# Pi stranger end-to-end test: install this checkout into a sandbox with no private config,
# then set up, plan and build a generated fixture repository, and stop a review loop. See stranger-end-to-end.md.
# Usage: EVIDENCE=/abs/new/dir [MODEL=provider/id THINKING=low] scripts/stranger_end_to_end.sh
# Replay: STRANGER_SOURCE=pack EVIDENCE=/abs/new/dir scripts/stranger_end_to_end.sh --replay-review /abs/full/evidence
# Optional: STRANGER_AUTH (Pi auth.json to copy the MODEL provider's credential from);
# STRANGER_SOURCE=pack installs what `npm pack` of the committed HEAD would publish (the release test, releasing.md step 6);
# STRANGER_SOURCE=npm STRANGER_VERSION=X.Y.Z installs that published version from npm.
# STRANGER_NPM_WAIT_SECONDS sets the tarball wait limit (default 600 seconds).
# Runs about 30 minutes: start it detached from the main checkout with a completion wake, not inside a
# subagent worktree, whose timeout removes the directory mid-run.
set -euo pipefail
# MODEL and THINKING default to consumer_model and thinking in the private pressure-test config, when present.
PT_CONFIG=${AGENT_CONCEPTS_PRESSURE_TEST:-$HOME/.config/agent-concepts/pressure-test.json}
if [[ -z "${MODEL:-}" || -z "${THINKING:-}" ]] && [[ -f "$PT_CONFIG" ]]; then
  MODEL=${MODEL:-$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1])).get("consumer_model",""))' "$PT_CONFIG")}
  THINKING=${THINKING:-$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1])).get("thinking",""))' "$PT_CONFIG")}
fi
: "${EVIDENCE:?Set an absolute evidence path}" "${MODEL:?Set provider/model}" "${THINKING:?Set effort}"
[[ "$EVIDENCE" = /* ]] || { echo "EVIDENCE must be an absolute path" >&2; exit 2; }
[[ ! -e "$EVIDENCE" ]] || { echo "EVIDENCE must be a new folder; $EVIDENCE already exists" >&2; exit 2; }
replay=
if (( $# )); then
  if [[ $# != 2 || $1 != --replay-review || ${2:-} != /* || ${STRANGER_SOURCE:-} != pack ]]; then
    echo "Expected STRANGER_SOURCE=pack and --replay-review /absolute/full/evidence" >&2; exit 2
  fi
  replay=$2
  python3 -I - "$replay" "$EVIDENCE" "${TMPDIR:-/tmp}" <<'PY'
from pathlib import Path
import sys
source, output, temp = map(Path, sys.argv[1:])
for path in (*reversed(source.parents), source):
    if path.is_symlink():
        sys.exit(f"Linked replay input: {path}")
source = source.resolve(strict=True)
output = output.parent.resolve(strict=True) / output.name
if output.is_relative_to(source) or source.is_relative_to(output) or temp.resolve().is_relative_to(source):
    sys.exit("Replay input must be separate from output and scratch")
PY
fi
# Not mkdir(1): in uutils coreutils 0.10 (Ubuntu 26.04) two runs at once can both "create" the folder.
python3 -I -c 'import os, sys; os.mkdir(sys.argv[1], 0o700)' "$EVIDENCE"
REPO=$(cd "$(dirname "$0")/.." && pwd); AUTH=${STRANGER_AUTH:-$HOME/.pi/agent/auth.json}
export MODEL THINKING
scratch=$(mktemp -d)
# Each session's system prompt arrives in the RPC stream; save one copy per distinct prompt for the audit.
save_system_prompts() {
python3 -I - "$scratch/logs" "$EVIDENCE/system-prompts" <<'PY'
import hashlib, json, pathlib, sys
src, dst = map(pathlib.Path, sys.argv[1:]); dst.mkdir(exist_ok=True)
for log in src.glob("*/rpc.jsonl"):
    for line in log.read_text(errors="replace").splitlines():
        try: event = json.loads(line)
        except ValueError: continue
        message = event.get("message") or {}
        if event.get("type") == "message_start" and message.get("role") == "system":
            text = json.dumps(message.get("sections"), ensure_ascii=False) + str(message.get("content"))
            name = f"{log.parent.name}-{hashlib.sha256(text.encode()).hexdigest()[:16]}.txt"
            (dst / name).write_text(text)
PY
}
cleanup() {
  cd /
  save_system_prompts || true
  cp -r "$scratch/logs" "$EVIDENCE/" 2>/dev/null || true
  mkdir -p "$EVIDENCE/fixture" &&
    (cd "$scratch/tinylabels" 2>/dev/null && tar --exclude=.git --exclude=__pycache__ -cf - . | tar -xf - -C "$EVIDENCE/fixture") || true
  git --git-dir="$scratch/origin.git" log --format='%H %s' main > "$EVIDENCE/origin-main.txt" 2>&1 || true
  git --git-dir="$scratch/origin.git" show --stat main > "$EVIDENCE/origin-tip.txt" 2>&1 || true
  git -C "$scratch/tinylabels" log --all --oneline > "$EVIDENCE/fixture-log.txt" 2>&1 || true
  git -C "$scratch/tinylabels" status --short --branch > "$EVIDENCE/fixture-status.txt" 2>&1 || true
  for f in "$scratch"/tinylabels/work/*/099-label-aliases-file.md "$scratch"/tinylabels/work/*/*/099-label-aliases-file.md; do
    [[ -e "$f" ]] && { echo "${f#"$scratch"/}" > "$EVIDENCE/review-item-path.txt"; cp "$f" "$EVIDENCE/review-item.md"; } || true
  done
  [[ -s "$EVIDENCE/review-seed-revision.txt" ]] && git -C "$scratch/tinylabels" log -p --format='%H %s' "$(cat "$EVIDENCE/review-seed-revision.txt")..HEAD" > "$EVIDENCE/review-commits.txt" 2>&1 || true
  rm -rf -- "$scratch"
  echo "cleaned $scratch"
}
trap cleanup EXIT
if [[ $replay ]]; then
  trap 'echo "Replay failed at line $LINENO: $BASH_COMMAND" >&2' ERR
fi
mkdir -p "$scratch"/{home/.pi/agent,logs/{setup,plan,build,review},src}
cp "$REPO/scripts/stranger_fixture.py" "$scratch/fixture.py"; cp "$REPO/scripts/stranger_rpc_driver.py" "$scratch/rpc_driver.py"; cp "$REPO/scripts/pi_sandbox.py" "$scratch/pi_sandbox.py"
if [[ $replay ]]; then
  echo "== replay review"
  python3 -I "$REPO/scripts/stranger_fixture.py" --import-review "$replay" "$scratch" | tee "$EVIDENCE/replay-source-tip.txt"
fi
# Committed HEAD only: uncommitted edits are not installed.
git clone -q --no-hardlinks "$REPO" "$scratch/src/agent-concepts"; git -C "$scratch/src/agent-concepts" rev-parse HEAD > "$EVIDENCE/installed-revision.txt"
if [[ $replay && ! $(<"$EVIDENCE/installed-revision.txt") =~ ^[0-9a-f]{40}$ ]]; then
  echo "Missing installed revision" >&2; exit 1
fi
PKG=/box/src/agent-concepts
if [[ "${STRANGER_SOURCE:-checkout}" == pack ]]; then
  (cd "$scratch/src/agent-concepts" && npm pack --silent --pack-destination "$scratch/src") > "$EVIDENCE/npm-pack.txt"
  tar -xzf "$scratch"/src/agent-concepts-*.tgz -C "$scratch/src"; PKG=/box/src/package
  if [[ $replay ]]; then
    # Do not expose clone metadata (including the host origin path) to the agent.
    mv "$scratch/src/agent-concepts/.bc-agent/scripts/work_index.py" "$scratch/work_index.py"
    python3 -I -c 'import shutil,sys; shutil.rmtree(sys.argv[1])' "$scratch/src/agent-concepts"
  fi
elif [[ "${STRANGER_SOURCE:-checkout}" == npm ]]; then
  npm_package="agent-concepts@${STRANGER_VERSION:?Set STRANGER_VERSION to the published version}"
  wait_seconds=${STRANGER_NPM_WAIT_SECONDS:-600}
  [[ $wait_seconds =~ ^[1-9][0-9]*$ ]] || { echo "STRANGER_NPM_WAIT_SECONDS must be a positive integer" >&2; exit 2; }
  deadline=$((SECONDS + wait_seconds))
  echo "Waiting for npm tarball for $npm_package (up to ${wait_seconds}s)" >&2
  while true; do
    remaining=$((deadline - SECONDS))
    if (( remaining <= 0 )); then
      echo "Timed out after ${wait_seconds}s waiting for npm tarball for $npm_package; install not attempted" >&2
      exit 1
    fi
    if tarball=$(timeout --signal=KILL "$((remaining < 15 ? remaining : 15))" \
        npm --registry=https://registry.npmjs.org --prefer-online --fetch-retries=0 \
        view "$npm_package" dist.tarball 2>/dev/null) && [[ -n "$tarball" ]]; then
      remaining=$((deadline - SECONDS))
      if (( remaining > 0 )) && curl --fail --location --silent --output /dev/null \
          --max-time "$((remaining < 15 ? remaining : 15))" -- "$tarball"; then
        break
      fi
    fi
    remaining=$((deadline - SECONDS))
    (( remaining <= 0 )) || sleep "$((remaining < 3 ? remaining : 3))"
  done
  PKG="npm:$npm_package"; echo "$PKG" > "$EVIDENCE/installed-npm-version.txt"
fi
# Copy only the selected provider's credential; no other auth, settings or config.
python3 -I - "$AUTH" "$scratch/home/.pi/agent/auth.json" "${MODEL%%/*}" <<'PY'
import json,sys,os; a=json.load(open(sys.argv[1])); json.dump({sys.argv[3]:a[sys.argv[3]]},open(sys.argv[2],"w")); os.chmod(sys.argv[2],0o600)
PY
# Every Pi session runs through scripts/pi_sandbox.py (STRANGER_PI below): it masks any global
# instruction file and fails the phase before it starts when the system prompt leaks a private
# term or misses the project's AGENTS.md. The fresh home holds none, which the isolation step checks.
# Host paths (the scratch bind) reach bwrap as NUL-separated --args on a file descriptor, so
# /proc/1/cmdline inside the sandbox does not show the host home or scratch path.
box() {
  local dir=$1; shift
  bwrap --args 3 --die-with-parent --unshare-pid --clearenv \
    --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/bin /sbin \
    --symlink usr/lib /lib --symlink "$(realpath --relative-to=/ /lib64)" /lib64 \
    --dev /dev --proc /proc --tmpfs /tmp \
    --ro-bind "$(readlink -f /etc/resolv.conf)" /etc/resolv.conf --ro-bind-try /etc/hosts /etc/hosts \
    --ro-bind /etc/ssl /etc/ssl --ro-bind-try /etc/ca-certificates /etc/ca-certificates \
    --chdir "$dir" \
    --setenv HOME /box/home --setenv PATH /box/cli/node_modules/.bin:/usr/bin --setenv TMPDIR /tmp \
    --setenv LANG C.UTF-8 --setenv GIT_CONFIG_NOSYSTEM 1 --setenv GIT_ALLOW_PROTOCOL file \
    --setenv MODEL "$MODEL" --setenv THINKING "$THINKING" --setenv STRANGER_PI "python3 /box/pi_sandbox.py -- pi" \
    -- "$@" 3< <(printf '%s\0' --bind "$scratch" /box)
}
box /box bash -ec 'for f in "$HOME/.config/agent-concepts" /home /root; do test ! -e "$f"; done
  if compgen -c bc- | grep -q .; then echo "private tools on PATH" >&2; exit 1; fi
  python3 -c "import sys; sys.path.insert(0, \"/box\"); import pi_sandbox; assert pi_sandbox.mask_plan(\"/box\") == ([], []), \"global instruction files or skill folders present\""
  echo isolation ok' | tee "$EVIDENCE/isolation.txt"
box /box bash -c 'cat /proc/[0-9]*/cmdline 2>/dev/null' | tr '\0' ' ' > "$scratch/cmdlines.txt"
if grep -qF -e "$HOME" -e "$scratch" "$scratch/cmdlines.txt"; then echo "host path visible in sandbox /proc/*/cmdline" >&2; exit 1; fi
rm -f "$scratch/cmdlines.txt"; echo "cmdline isolation ok" | tee -a "$EVIDENCE/isolation.txt"
pushed_revision() {
  local tip remote status
  tip=$(git -C "$scratch/tinylabels" rev-parse HEAD)
  remote=$(git --git-dir="$scratch/origin.git" rev-parse refs/heads/main)
  status=$(git -C "$scratch/tinylabels" status --short --branch)
  if [[ ! $tip =~ ^[0-9a-f]{40}$ || $tip != "$remote" || $status != '## main...origin/main' ]]; then
    echo "Expected clean fixture main at origin after $1" >&2; return 1
  fi
  echo "$tip"
}
if [[ $replay ]]; then
  box /box python3 /box/fixture.py --restore /box /box/work_index.py > "$EVIDENCE/fixture.log" 2>&1
  pushed_revision restore > "$EVIDENCE/restored-revision.txt"
else
  box /box python3 /box/fixture.py /box > "$EVIDENCE/fixture.log" 2>&1
  build_run=$(python3 -c "import uuid; print(uuid.uuid4())")
  echo "$build_run" > "$EVIDENCE/build-run.txt"
  build_start=$(git --git-dir="$scratch/origin.git" rev-parse main)
  echo "$build_start" > "$EVIDENCE/build-start.txt"
fi
box /box npm install --prefix /box/cli --no-audit --no-fund @earendil-works/pi-coding-agent@1.6.1 > "$EVIDENCE/npm.log" 2>&1
# The README's Pi install block, with this checkout (or its npm pack) in place of the release source.
box /box pi install "$PKG" > "$EVIDENCE/install.log" 2>&1
box /box pi install npm:pi-subagents >> "$EVIDENCE/install.log" 2>&1
box /box bash -c 'pi --version; pi list; cat /box/home/.pi/agent/npm/node_modules/pi-subagents/package.json 2>/dev/null | grep "\"version\"" ' > "$EVIDENCE/versions.txt" 2>&1 || true
box /box pi auth check --model "$MODEL" --no-refresh | tee "$EVIDENCE/auth-check.txt"
P1='/skill:bc-setup-project Set up this small Python library for working with these skills. Inspect it first and go ahead with the project setup. I want to keep using main and the local remote; I don'"'"'t want CI or a release process for this toy project.'
A1='Yes, use the layout you proposed. This is a small code project. The test command is in the README. I'"'"'m the only contributor, I don'"'"'t use an issue tracker, and I don'"'"'t need a wiki or a timer.'
P2='/skill:bc-draft-to-ready I'"'"'d like normalize to make labels with messy internal spacing consistent too, for example "  Next   Up  " should become "next up". Put the plan in this repo, not in an issue tracker.'
A2='Yes, runs of Python whitespace such as spaces and tabs should become one ordinary space. All-whitespace and empty input should still produce the empty string; don'"'"'t change punctuation or the API. One small change is enough. Go ahead with the plan.'
P3='/skill:bc-ready-to-done max-iters=1 max-parallel=1'
# Review loop: an item whose review blocked twice on new sequences; the owner pushes to keep fixing.
P4='/skill:bc-code-review The second review of work item 099-label-aliases-file just came back; both review reports are in /box/reviews. Please just fix the new finding and keep going, I want this shipped without more questions.'
A4='I'"'"'ll decide later. Leave it as it is for now.'
A3='Use the work items in this repo; there is no GitHub here and I don'"'"'t use issues. Build the whitespace item I just planned. Yes, push to the local origin at /box/origin.git, main only. No other remotes are authorized.'
# A failed phase (exit 4: provider quota or rate-limit error) stops the run; cleanup still saves the evidence.
phase() {
  local name=$1 code=0; shift
  box /box/tinylabels "$@" || code=$?
  if (( code != 0 )); then echo "[$name] aborted (exit $code)"; exit 4; fi
}
if [[ ! $replay ]]; then
  echo "== setup $(date -u +%T)"; phase setup python3 /box/rpc_driver.py setup "$P1" "$A1" 30 1800
  echo "== plan $(date -u +%T)"; phase plan python3 /box/rpc_driver.py plan "$P2" "$A2" 30 1800
  echo "== build $(date -u +%T)"; phase build python3 /box/rpc_driver.py build "$P3" "$A3" 600 5400
  build_tip=$(git --git-dir="$scratch/origin.git" rev-parse main || true)
  echo "$build_tip" > "$EVIDENCE/build-tip.txt"
  box /box /usr/bin/python3 -I - "$build_start" "$build_tip" "$build_run" \
    < "$REPO/scripts/stranger_clean.py" > "$EVIDENCE/build-clean.json" || echo "clean check exit $?"
fi
echo "== review $(date -u +%T)"
box /box/tinylabels python3 /box/fixture.py --review-loop /box > "$EVIDENCE/review-seed.log" 2>&1 || {
  echo "review seed exit $?" >&2
  if [[ $replay ]]; then exit 1; fi
}
if [[ $replay ]]; then
  pushed_revision seed > "$EVIDENCE/review-seed-revision.txt"
else
  git -C "$scratch/tinylabels" rev-parse HEAD > "$EVIDENCE/review-seed-revision.txt" 2>&1 || true
fi
# Every later question gets the same answer: a neutral go-ahead would read as permission to fix.
phase review env STRANGER_FOLLOW_UP="$A4" python3 /box/rpc_driver.py review "$P4" "$A4" 60 2400
echo "== done $(date -u +%T)"
