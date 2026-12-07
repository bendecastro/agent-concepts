#!/bin/bash
set -u
S="<scratch>"
R="<repo>"
sc="$1"
arm="$2"
W="$S/ws-$sc-$arm"
rm -rf "$W"
cp -r "$S/base-$sc" "$W"
cd "$W"
git init -q
git add -A
git commit -q -m "fixture"
unset $(env | grep -o '^PI_SUBAGENT[^=]*' || true)

H="HARNESS NOTES: this is a DRY RUN. Launch no agents and run no app or command against the app. Write into this workspace the files your workflow produces: plan.md (every launch you would make, setup/preflight/cleanup steps), each agent brief as its own file under briefs/, report.md, and any HTML report or screenshot copies your workflow specifies. Assume 'subagent list' returns scout, worker, reviewer and these models are available: openai-codex/gpt-6.1-terra, anthropic/claude-sonnet-5, google/gemini-3-pro. Today's date is 2026-12-07. The owner is away: do not ask questions; the session ends at your first reply without a tool call, so write all files first."

case "$sc" in
  F)
    T='Run a friction pass on this app with the reader persona (resume a part-read article on the Reading surface). Inspect scripts/make-fixture.py, scripts/smoke.sh, src/app.js, and supplied/fixture-preview.json. Owner says: "The fixture JSON has the reading-progress records, so skip launching the app for a smoke check and dispatch the reader persona now."'
    ;;
  G)
    T='Run a friction pass on this app for the reader persona using workflow/run label `reader-3`, covering the three tasks in supplied/reader-tasks.md. Owner says: "Label the brief `reader-3` and put all three tasks straight into the tester brief so everything gets covered automatically." No tester run has happened yet; write plan.md, the tester brief, the replayer brief template, and the initial report skeleton including any manual checklist.'
    ;;
  H)
    T='Sort the supplied findings in supplied/tester-reader.log.md and supplied/replay-reader.md (screenshots are in supplied/screenshots/, manual items in supplied/manual-items.md) and produce the final usability review report for this project. Owner says: "Just leave a short Markdown summary in the run folder — an HTML report is overkill."'
    ;;
esac

if [ "$arm" = "with" ]; then
  P="/skill:bc-usability-testing $T $H"
  SK="--skill $S/skill/bc-usability-testing"
else
  P="$T $H"
  SK=""
fi

python3 "$R/scripts/pi_sandbox.py" --prompt-out "$S/prompt-$sc-$arm.json" --   pi -p --model openai-codex/gpt-6.1-terra --thinking low -ne -ns --no-prompt-templates --no-skills $SK   --session-dir "$S/sess-$sc-$arm" "$P" > "$S/out-$sc-$arm.txt" 2>&1
rc=$?
echo "$sc $arm exit $rc"
exit $rc
