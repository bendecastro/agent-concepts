set -u
cd /box
echo "## install"; npm install --prefix /box/cli --no-audit --no-fund @earendil-works/pi-coding-agent@1.6.1 >/box/npm.log 2>&1; echo "npm exit $?"
pi install npm:pi-subagents >/box/install.log 2>&1; echo "pi install exit $?"
echo "## versions"; pi --version; grep '"version"' /box/home/.pi/agent/npm/node_modules/pi-subagents/package.json
B=/box/home/.pi/agent/npm/node_modules/pi-subagents/bundle
echo "## renderer chunk (files defining renderSubagentResult)"; grep -l "function renderSubagentResult(" $B/*.js | sed 's#.*/##'
echo "## carry-patch markers in stock bundle (expect 0 each)"
for m in bc-model-role-color bc-thinking-level-color bc-compact-one-line; do printf '%s: ' $m; cat $B/*.js | grep -c -- "$m"; done
echo "## patch anchors present in stock renderer chunk (patches edit only this chunk)"
R=$(grep -l "function renderSubagentResult(" $B/*.js)
for a in 'function themeBold(theme, text) {' 'function modelThinkingBadge(' '  childThinkingLevel,' '  if (jobs.length === 0) return [];' '      cachedLines = (collapsed ? ' '  const d = result.details;'; do printf '%s => %s\n' "$a" "$(grep -cF -- "$a" $R)"; done
echo "## session folder for cwd /box/home/proj, stock Pi 1.6.1"
M=/box/cli/node_modules/@earendil-works/pi-coding-agent/dist/core/session-manager.js
grep -c "readSessionCwdAliases" $M /box/cli/node_modules/@earendil-works/pi-coding-agent/dist/bundle/chunks/*.js | awk -F: '{s+=$2} END {print "readSessionCwdAliases occurrences: " s}'
node --input-type=module -e "import('$M').then(m=>console.log('no aliases setting:', m.getDefaultSessionDir('/box/home/proj')))"
printf '{"sessionCwdAliases":[{"name":"Proj","paths":["/box/home"]}]}\n' > /box/home/.pi/agent/settings.json
node --input-type=module -e "import('$M').then(m=>console.log('with sessionCwdAliases setting:', m.getDefaultSessionDir('/box/home/proj')))"
echo "## sessions dir listing"; ls /box/home/.pi/agent/sessions
