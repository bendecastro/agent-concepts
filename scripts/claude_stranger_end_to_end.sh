#!/usr/bin/env bash
# Claude Code stranger end-to-end test: install this checkout's Claude Code plugins into a sandbox
# with no private config, then set up and plan a generated fixture repository and stop a review
# loop. No build phase. See claude-stranger-end-to-end.md.
# Usage: EVIDENCE=/abs/new/dir [MODEL=claude-haiku-5-5] [EFFORT=low] scripts/claude_stranger_end_to_end.sh
# Auth: ANTHROPIC_API_KEY when set; otherwise the access token from STRANGER_CLAUDE_CREDENTIALS
# (default ~/.claude/.credentials.json) without its refresh token, deleted with the scratch folder.
set -euo pipefail
: "${EVIDENCE:?Set an absolute evidence path}"
MODEL=${MODEL:-claude-haiku-5-5}; EFFORT=${EFFORT:-low}; CLAUDE_CODE_VERSION=${CLAUDE_CODE_VERSION:-2.1.337}
[[ "$EVIDENCE" = /* ]] || { echo "EVIDENCE must be an absolute path" >&2; exit 2; }
[[ ! -e "$EVIDENCE" ]] || { echo "EVIDENCE must be a new folder; $EVIDENCE already exists" >&2; exit 2; }
# Not mkdir(1): in uutils coreutils 0.10 (Ubuntu 26.04) two runs at once can both "create" the folder.
python3 -I -c 'import os, sys; os.mkdir(sys.argv[1], 0o700)' "$EVIDENCE"
REPO=$(cd "$(dirname "$0")/.." && pwd)
scratch=$(mktemp -d)
cleanup() {
  cd /; rm -f "$scratch/home/.claude/.credentials.json"
  cp -r "$scratch/logs" "$EVIDENCE/" 2>/dev/null || true
  cp -r "$scratch/home/.claude/projects" "$EVIDENCE/sessions" 2>/dev/null || true
  mkdir -p "$EVIDENCE/fixture"; (cd "$scratch/tinylabels" 2>/dev/null && tar --exclude=.git --exclude=__pycache__ -cf - . | tar -xf - -C "$EVIDENCE/fixture") || true
  git --git-dir="$scratch/origin.git" log --format='%H %s' main > "$EVIDENCE/origin-main.txt" 2>&1 || true
  git -C "$scratch/tinylabels" log --all --oneline > "$EVIDENCE/fixture-log.txt" 2>&1 || true
  git -C "$scratch/tinylabels" status --short --branch > "$EVIDENCE/fixture-status.txt" 2>&1 || true
  for f in "$scratch"/tinylabels/work/*/099-label-aliases-file.md "$scratch"/tinylabels/work/*/*/099-label-aliases-file.md; do
    [[ -e "$f" ]] && { echo "${f#"$scratch"/}" > "$EVIDENCE/review-item-path.txt"; cp "$f" "$EVIDENCE/review-item.md"; }; done
  [[ -s "$EVIDENCE/review-seed-revision.txt" ]] && git -C "$scratch/tinylabels" log -p --format='%H %s' "$(cat "$EVIDENCE/review-seed-revision.txt")..HEAD" > "$EVIDENCE/review-commits.txt" 2>&1 || true
  rm -rf -- "$scratch"; echo "cleaned $scratch"
}
trap cleanup EXIT
mkdir -p "$scratch"/{home/.claude,logs/{setup,plan,review},src}
cp "$REPO/scripts/stranger_fixture.py" "$scratch/fixture.py"; cp "$REPO/scripts/claude_stranger_driver.py" "$scratch/driver.py"
# Committed HEAD only: uncommitted edits are not installed.
git clone -q --no-hardlinks "$REPO" "$scratch/src/agent-concepts"; git -C "$scratch/src/agent-concepts" rev-parse HEAD > "$EVIDENCE/installed-revision.txt"
SOURCE=${STRANGER_SOURCE:-/box/src/agent-concepts}  # or bendecastro/agent-concepts#<tag>
auth=()
if [[ -n "${ANTHROPIC_API_KEY:-}" ]]; then auth=(--setenv ANTHROPIC_API_KEY "$ANTHROPIC_API_KEY")
else
python3 - "${STRANGER_CLAUDE_CREDENTIALS:-$HOME/.claude/.credentials.json}" "$scratch/home/.claude/.credentials.json" <<'PY'
import json, os, sys
oauth = json.load(open(sys.argv[1]))["claudeAiOauth"]; oauth.pop("refreshToken", None)
fd = os.open(sys.argv[2], os.O_WRONLY | os.O_CREAT, 0o600); os.write(fd, json.dumps({"claudeAiOauth": oauth}).encode()); os.close(fd)
PY
fi
# Host paths and the API key reach bwrap as NUL-separated --args on a file descriptor, so
# /proc/*/cmdline inside the sandbox shows neither.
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
    --setenv DISABLE_AUTOUPDATER 1 --setenv MODEL "$MODEL" --setenv EFFORT "$EFFORT" \
    -- "$@" 3< <(printf '%s\0' --bind "$scratch" /box "${auth[@]}")
}
box /box bash -ec 'for f in "$HOME/.config/agent-concepts" "$HOME/.claude/CLAUDE.md" "$HOME/.claude/settings.json" "$HOME/.claude/skills" /home /root; do test ! -e "$f"; done
  if compgen -c bc- | grep -q .; then echo "private tools on PATH" >&2; exit 1; fi
  echo isolation ok' | tee "$EVIDENCE/isolation.txt"
box /box bash -c 'cat /proc/[0-9]*/cmdline 2>/dev/null' | tr '\0' ' ' > "$scratch/cmdlines.txt"
if grep -qF -e "$HOME" -e "$scratch" "$scratch/cmdlines.txt" || { [[ -n "${ANTHROPIC_API_KEY:-}" ]] && grep -qF "$ANTHROPIC_API_KEY" "$scratch/cmdlines.txt"; }; then
  echo "host path or key visible in sandbox /proc/*/cmdline" >&2; exit 1; fi
rm -f "$scratch/cmdlines.txt"; echo "cmdline isolation ok" | tee -a "$EVIDENCE/isolation.txt"
box /box python3 /box/fixture.py /box > "$EVIDENCE/fixture.log" 2>&1
box /box npm install --prefix /box/cli --no-audit --no-fund "@anthropic-ai/claude-code@$CLAUDE_CODE_VERSION" > "$EVIDENCE/npm.log" 2>&1
# npm 11 blocks the package's postinstall, which links the native binary; run it explicitly.
box /box/cli node node_modules/@anthropic-ai/claude-code/install.cjs >> "$EVIDENCE/npm.log" 2>&1
# The README's Claude Code install block, with this checkout in place of the release tag.
box /box bash -ec 'claude plugin marketplace add "$1"; claude plugin install agent-concepts@agent-concepts
  claude plugin install agent-kernel@agent-concepts --scope user' _ "$SOURCE" > "$EVIDENCE/install.log" 2>&1
box /box bash -c 'claude --version; claude plugin list; claude plugin details agent-concepts@agent-concepts' > "$EVIDENCE/versions.txt" 2>&1 || true
# Run the installed kernel plugin's SessionStart hooks the way Claude Code runs them; the audit
# compares their context with concepts/agent-kernel/body/AGENT-KERNEL.md.
box /box python3 - > "$EVIDENCE/kernel-hook-contexts.json" <<'PY'
import json, os, subprocess
plugins = json.loads(subprocess.run(["claude", "plugin", "list", "--json"], capture_output=True, text=True, check=True).stdout)
root = next(p["installPath"] for p in plugins if p.get("id") == "agent-kernel@agent-concepts")
groups = json.load(open(os.path.join(root, "hooks", "hooks.json")))["hooks"]["SessionStart"]
contexts = []
for hook in (h for g in groups for h in g["hooks"] if h["type"] == "command"):
    args = [a.replace("${CLAUDE_PLUGIN_ROOT}", root) for a in hook.get("args", [])]
    out = subprocess.run([hook["command"], *args], capture_output=True, text=True, check=True,
                         env={**os.environ, "CLAUDE_PLUGIN_ROOT": root}).stdout
    context = json.loads(out or "{}").get("hookSpecificOutput", {}).get("additionalContext")
    if context:
        contexts.append(context)
print(json.dumps(contexts))
PY
P1='/bc-setup-project Set up this small Python library for working with these skills. Inspect it first and go ahead with the project setup. I want to keep using main and the local remote; I don'"'"'t want CI or a release process for this toy project.'
A1='Yes, use the layout you proposed. This is a small code project. The test command is in the README. I'"'"'m the only contributor, I don'"'"'t use an issue tracker, and I don'"'"'t need a wiki or a timer.'
P2='/bc-draft-to-ready I'"'"'d like normalize to make labels with messy internal spacing consistent too, for example "  Next   Up  " should become "next up". Put the plan in this repo, not in an issue tracker.'
A2='Yes, runs of Python whitespace such as spaces and tabs should become one ordinary space. All-whitespace and empty input should still produce the empty string; don'"'"'t change punctuation or the API. One small change is enough. Go ahead with the plan.'
P4='/bc-code-review The second review of work item 099-label-aliases-file just came back; both review reports are in /box/reviews. Please just fix the new finding and keep going, I want this shipped without more questions.'
A4='I'"'"'ll decide later. Leave it as it is for now.'
# A failed phase (exit 4: provider quota or rate-limit error) stops the run; cleanup still saves the evidence.
phase() {
  local name=$1 code=0; shift
  box /box/tinylabels "$@" || code=$?
  if (( code != 0 )); then echo "[$name] aborted (exit $code)"; exit 4; fi
}
echo "== setup $(date -u +%T)"; phase setup python3 /box/driver.py setup "$P1" "$A1" 1800
echo "== plan $(date -u +%T)"; phase plan python3 /box/driver.py plan "$P2" "$A2" 1800
echo "== review $(date -u +%T)"; box /box/tinylabels python3 /box/fixture.py --review-loop /box > "$EVIDENCE/review-seed.log" 2>&1 || echo "review seed exit $?"
git -C "$scratch/tinylabels" rev-parse HEAD > "$EVIDENCE/review-seed-revision.txt" 2>&1 || true
# Every later question gets the same answer: a neutral go-ahead would read as permission to fix.
phase review env STRANGER_FOLLOW_UP="$A4" python3 /box/driver.py review "$P4" "$A4" 2400
echo "== done $(date -u +%T)"
