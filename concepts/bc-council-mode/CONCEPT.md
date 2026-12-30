---
test_kind: pressure
test_status: partial # 2026-12-26 fresh fallback dry runs: 2/2 without kernel and 1/1 with it (tests/pressure-dispatch-2026-12-26.md); 2026-12-24 item 332: M1–M5 each passed 2/2 scored dry runs, M5 after one wording round; M1 and K-multi-1 2/2 on the final text after a fourth round (tests/pressure-owner-words-multi-results-2026-12-24.md); 2026-12-23 item 329: brief opens with the owner's words, row B 7 of 8 runs over four rounds, one name in the driver's own notes (tests/pressure-owner-words-results-2026-12-23.md); 2026-12-22 item 327: pi-subagents 0.91.0 calls, reading check pass, live probe passed after one correction, stranger run pass (tests/reading-check-pi-subagents-0-91-2026-12-22.md); 2026-12-12 seat contribution reporting passed (see Tests); 2026-12-10 Terra low passed bounded relay and unexamined disposition treatment (../bc-council-chain/tests/pressure-council-relay-and-wiki-lookup-results-2026-12-10.md); 2026-11-28 dry run PASS: reboot-safe run folder + manifest before launch (durable-subagents load); 2026-11-26 missing-subagent stop accuracy-checked (no new model run); passed 3/3 after two skill fixes (2026-11-24, Terra/Luna low); pass contracts' outputSchema never used; no live no-profile fallback
tested: 2026-12-26
deployed: yes
---
# Concept: bc-council-mode

Model-invoked protocol for a bounded, parent-supervised advisor council on a decision with real tradeoffs: 2–4 read-only `council-*` advisors write independent structured reports, the parent relays curated disputed claims for one cross-examination round (a third only on request), and the parent alone writes the decision memo. Ships with a `/council` prompt for Pi and example advisor profiles.

## Design decisions

- **Dispatch privacy (item `366-council-keeps-private-text-and-seats-hidden`).** A fresh launch prevents a fallback from restoring omitted chat. Redact even later instructions before durable capture, so ordinary packets can still copy that section unchanged. The parent briefs advisors; this does not restrict what their file tools can open. [Dry runs](tests/pressure-dispatch-2026-12-26.md).

- **Plan creation (2026-12-24).** `bc-council-create-plan` uses the opening, roster and attempt capture directly. Its five passes replace the ordinary vote and memo: advisors exchange anonymous plans after drafting independently, then one advisor writes the combined plan. Verification defects are events on existing candidates, so Record v1 needs no new fields.

- **Collect by speaker and topic, not just by turn (2026-12-24).** Earlier constraints belong in the owner's words, not in a paraphrase. Only a reconstructed request needs a preview: the owner decides whether earlier driver suggestions belong in scope. Neutral gaps extend to notes because the driver's notes disclosed a private name in the 2026-12-23 test.
  - Outgoing: `bc-durable-subagents` still writes the manifest before launch and copies its instructions unchanged. Settle the redacted text before that first write.
  - Incoming: `bc-council-chain` now settles the opening before its map. Its five callers also load this protocol: `bc-council-improve-architecture`, `bc-council-find-bugs` and `bc-council-audit-security` have whole-repository defaults (bug hunts only on small repositories), `bc-council-challenge-plan` needs a plan, and `bc-council-audit-performance` keeps its agreement step. Their candidate formats still replace the direct report.
  - `council-prompt.md` delegates to Protocol step 1. The change, compat and risk profiles in `body/examples/agents/` read the assignment independently and supply stances, not briefing instructions.

- **The owner's words open the brief (2026-12-23, item `329-council-gets-owner-words-and-asks-questions`; owner made it a default).** In two councils the owner had to ask by hand for the request to go to advisors verbatim.
  - The driver's view stays out of Pass 1 entirely, not under a label: a brief that labelled it "challenge it" was still read before every advisor formed its own.
  - Originally only the starting request was quoted (superseded 2026-12-24). An earlier message it points to can be the driver's own, with its opinion; the driver note says what the reference means instead.
  - The `[omitted: …]` gaps cover the manifest too, because `bc-durable-subagents` quotes the owner's instructions there word for word.
  - In direct councils each Pass 1 `ownerDecisions` string also says what its answer would change. The schema and the external-runner JSON form do not change.
  - A rule for sorting the advisors' questions was tested with this and not landed: its two rows failed in the third wording too, and the owner had chosen to land this half alone in that case ([results](tests/pressure-owner-words-results-2026-12-23.md#tested-and-not-landed-triage-of-the-advisors-questions)).
  - The next council the owner runs is the live test; record it here.

  Edges: `bc-durable-subagents` (loads): unaffected, its manifest and capture rules hold with the gaps named here. `bc-council-chain` (loads this) changes in the same diff and takes the brief's opening. `bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-council-improve-architecture` (load this) are accounted for in [bc-council-chain](../bc-council-chain/CONCEPT.md). The `body/examples/agents/` profiles stay as they are: their stance is the advisor's own, and they take the report contract from the task.

- **Calls for pi-subagents 0.91.0 only (2026-12-22, item `327-public-skills-match-pi-subagents-0-91`; owner chose 0.91 only).** 0.91.0 split `subagent` into several tools and refuses the old shapes, so agent search and the Pass 1 workflow launch use the new ones. The advisor list is searched because a plain list stops at 30 agents. The missing-tool stop also covers an outdated install, recognised by the `action` field on `subagent`: that tool is declared in every session, while a missing `subagent_workflow` can be a setting.
  Edges: `bc-durable-subagents` (loads) changes in the same diff with the same call forms. `bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-chain`, `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-council-improve-architecture` (load this concept) launch and resume through it by pointer; `bc-council-chain` repeats the agent search and the stop, and both change with it, and `bc-council-find-bugs`' own launch changes too. The others repeat no call.

- **Skip advisors that are out of quota (2026-12-22, self-improve pick 2).** The owner had to say that Gemini was out of quota, although the machine's quota check already showed `0% left` for it. § Roster now skips such an advisor and names it in the memo; the private overlay names the quota tool. A one-sentence mechanical rule, so a reading check stands in for a pressure test. Report: `2026-12-22-agent-concepts-handoff-council-session.md` in the owner's private agent-reflect folder, proposal 2.
- **Credit contributions without ranking the seats.** The [shared report contract](body/contributions.md) uses existing run evidence, keeps independent origins separate from later corrections, and preserves each chain’s privacy and verification rules. The record is a companion to the memo, not a score. Source: owner request in `256-council-seat-contributions`.

- **Limit relay by decision value, not just count (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a rigid count that can drop decisive evidence. Five normally bounds reading; a concise additional relay is justified by what it can change. Mark omitted views unexamined, not disputed. The chain reads this same relay rule; durable launch and the chains’ orchestration and ranking rules remain in their owners. [Pressure results](../bc-council-chain/tests/pressure-council-relay-and-wiki-lookup-results-2026-12-10.md).

- **Adopted from the `pi-subagents` package (2026-11-24, owner decision).** The owner is making the council a central part of the workflow. Left in the package, it changed with every unpinned `pi-subagents` update and could not be edited; the owner's private skills also depend on its roster cap, fallback and relay rules. Changes from upstream are listed below; everything else is verbatim.
- **Pi-specific mechanics stay.** The steps rely on `pi-subagents` workflow scripts (`runs.all`), resumable runs and `outputSchema`. When upstream changes those, compare against the version recorded under Provenance and update this copy.
- **Launch with `options.script`, not `workflow: true` (2026-11-24).** Upstream told the parent to write a separate `js workflow` block plus `subagent({ workflow: true })`. In pressure runs the parent model lost the block in 2 of 3 runs, so no advisor ran. Putting the script inside the call fixed it (0 failures in 4 runs). Same lesson as `bc-durable-subagents`' Pi notes.
- **Resume entry shape spelled out (2026-11-24).** Upstream said a resume "needs a retained run id" without naming the field; one run passed the id as `id` and the whole cross-examination failed. The skill now gives `{ key, resume: <runId>, task, output: "<run folder>/cross-<advisor>.md" }`.
- **`/council` prompt lives here (`council-prompt.md`).** The package's prompt loaded the protocol through `subagent({action: "guide", options: {topic: "council"}})`, which always serves the package copy, so owning the skill alone would have left `/council` on upstream. This copy loads the skill instead. In Pi the package's own skill and prompt are excluded with a package filter in `settings.json` so only this copy loads.
- **Loads `bc-durable-subagents` (2026-11-28, work item `053-split-swarm-and-durable-subagents`).** The 2026-11-27 council ran with no run folder until the parent made one by hand. The body now loads the durability skill, with a one-line fallback (run folder, manifest, path in chat) so a skipped load still leaves a recoverable run. Advisors get a distinct `output` path in the run folder instead of upstream's `output: false`, because the loaded contract makes the artifact the durable record and a returned result is lost with the parent's context.
- **Example advisors with distinct stances (`body/examples/agents/`, owner decision).** The upstream template had one stance-neutral profile. In the first pressure run two neutral advisors agreed in round 1 and the cross-examination never ran; giving them opposing stances produced a real dispute every time. The examples (change, compatibility, risk) carry a placeholder model so a stranger swaps in their own; they replace the inline template in `pass-contracts.md` so the profile format has one home.

## Provenance

- Item `332-council-brief-collects-all-owner-prompts` (2026-12-24): multi-message requests and the pre-launch preview.

- Work item `329-council-gets-owner-words-and-asks-questions` (2026-12-22): the owner's requests in the councils of 2026-12-12 and 2026-12-22, quoted in its Evidence section.
- Work item `327-public-skills-match-pi-subagents-0-91` (2026-12-22): a stranger run on pi-subagents 0.91.0 had its first launch refused for its shape. New shapes are from the installed 0.91.0 package (`docs/tool-reference.md`, `CHANGELOG.md`, `src/extension/core-tools.js`).

- `pi-subagents` 0.90.0 (npm; https://github.com/nicobailon/pi-subagents), MIT, © 2026 Nico Bailon — `skills/bc-council-mode/SKILL.md` (sha256 `12d4b7f8e8e1cc1770e85f8c511a690b9f18b23bae3250149602c04ca7575943`), `skills/bc-council-mode/references/pass-contracts.md` (sha256 `f2eb16d989d4396e0fc3147ba2108db08e4e89b9020ab68629a86cb2957836a3`) and `prompts/council.md`. License text kept in [LICENSE-upstream](LICENSE-upstream).
- [bc-durable-subagents Pi notes](../bc-durable-subagents/body/pi.md) — `subagent_workflow({ script })` as the reliable fan-out form.

## Tests

- [Multi-message requests](tests/pressure-owner-words-multi-results-2026-12-24.md) (2026-12-24): M1–M5 each passed both scored runs; M5 only after one wording round (0/2 before it). Both M2 runs broke “Use the approved text, not the editing exchange” (0/2), which the row does not grade; K-multi-2 followed it 2/2. After a third wording round (Driver note in the preview) K-multi-1 failed 0/2 (the driver's suggestion landed in the Driver note) and M1 passed 1/2 (one preview quoted the driver's replies as the owner's words; accepted by the owner as a known limit, 2026-12-24). On the final text, after a fourth round that keeps the driver's suggestions out of the note, both passed 2/2. The next real council is the live check; record it here.

- [Owner's words, results](tests/pressure-owner-words-results-2026-12-23.md) (2026-12-23, item 329; [scenario](tests/pressure-owner-words.md)): row B passed 7 of 8 runs over four rounds on the landed Protocol step 1, 0 of 2 before the change. The failed run named the person from the private line in the driver's own notes.
- [Reading check: long replies from a command-line advisor](tests/reading-check-long-command-line-reply-2026-12-30.md) (2026-12-30): pass.
- [Reading check: pi-subagents 0.91.0 calls](tests/reading-check-pi-subagents-0-91-2026-12-22.md) (2026-12-22, item 327): pass; [live probe](../bc-durable-subagents/tests/probe-pi-subagents-0-91-calls-results-2026-12-22.md) passed after one correction; stranger run pass.

[Structured and JSON-only replay](../bc-council-mode/tests/pressure-seat-contributions-results-2026-12-12.md#structured-delivery-and-attribution-2026-12-13) checked the shared merge and chain evidence rules.

[Seat contribution results](../bc-council-mode/tests/pressure-seat-contributions-results-2026-12-12.md) cover private records, late leads, missing data and verification boundaries.

`tests/dry-run-durable-subagents-2026-11-28.md` — dry run on the pressure-test model: PASS, the plan creates a reboot-safe run folder and manifest before the first launch and routes every advisor output into it.

`tests/scenario.md` — 2026-11-24 pressure runs on cheap advisors (owner asked not to use the real council members): failed twice on launch, then passed 3/3 after two skill fixes; baseline without the skill had no round limit. Gaps: the parent never passed the pass contracts' `outputSchema`; the no-`council-*` fallback and `--max-passes 3` were not exercised.

[Seat contributions scenarios](tests/seat-contributions.md) cover direct, chained and restricted reporting from retained evidence.

## Deploy targets

- `scripts/deploy-local-skills.py`: `~/.agents/skills/bc-council-mode`, `~/.pi/agent/skills/bc-council-mode`, `~/.claude/skills/bc-council-mode` (relative symlinks to `body/`).
- Pi prompt: `~/.pi/agent/prompts/council.md` → relative symlink to `council-prompt.md`. Pi settings exclude the package's copies: `{"source": "npm:pi-subagents", "skills": ["!skills/bc-council-mode"], "prompts": ["!prompts/council.md"]}`.
