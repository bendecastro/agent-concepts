---
name: bc-council-chain
description: "Shared recipe loaded by bc-council-* chain skills (for example bc-council-improve-architecture) that run a parent skill through the advisor council: roster, one shared map, pass 1 independent candidates, citation-checked merge, pass 2 cross-examination, advisor fallbacks and sandbox-copy cleanup. Not run directly: a chain loads it and supplies the job-specific parts. Pi only: needs the pi-subagents `subagent` tool."
---

# Council chain recipe

A `bc-council-<job>` skill runs a parent skill through the advisor council. This file holds the council steps every chain shares. Load `bc-council-mode` with it: that skill says how to brief, launch, relay to and resume advisors, and sets the pass and roster caps. Where this file and the chain are silent, `bc-council-mode` and the chain's parent skill decide.

If the `subagent` tool is missing, stop and tell the user to install `pi-subagents` and restart Pi. If `~/.config/agent-concepts/overlays/bc-council-chain.md` exists, read it: it names this machine's roster, map-scout model and which advisors are sandboxed. Without the overlay, use the roster and routing rules below.

## What a chain must define

A chain names each of these; this recipe leaves them open:

- **Parent skill** and the pre-reading the parent does before the map (the parent skill's first step).
- **Map contents:** what the scout records about the code, beyond `file:line` for every claim.
- **Brief extras:** paths and context every advisor receives besides the map, and recorded rejections not to re-propose.
- **Focuses or stances** dealt to advisors, if any.
- **Candidate format** advisors return in pass 1, with an `Evidence:` field of `file:line` citations.
- **Duplicate rule:** when two candidates are the same one.
- **Verdict or agreement rule** that ranks candidates after pass 2, with thresholds as shares of N.
- **Report and filing:** what the report adds per candidate, and how chosen items are filed (header lines, hand-offs).

## 1. Roster: whoever is on the council today

The council changes over time. Never hard-code advisor names in a chain. Run `subagent({ action: "list" })` and take every executable profile whose name starts with `council-`. If the overlay sets a roster, apply it to that list: a named list keeps only those advisors, an exclusion drops the ones it names. Use the result up to the four-advisor cap in `bc-council-mode`. With more than four, ask the user which four. With fewer than two, follow `bc-council-mode`'s fallback and say so in the report. To set up advisors, start from `bc-council-mode`'s example profiles and give each a different model.

Write every threshold as a share of the roster size N, never as a fixed count. Why: a rule written for three advisors silently breaks when a fourth joins.

Before launching an advisor that runs through an external agent harness, check that its permission mode asks before edits: the harness's native tools are outside the read-only profile.

If an advisor's sandbox cannot read the run directory (some external harnesses can read only the tree under their working folder), copy the map and brief to `.git/council-<run-dir name>/` inside that tree (git ignores it) and give that advisor those paths; step 6 deletes the copy. Why: in the first live run such an advisor was refused twice and needed three launches, about 30 minutes.

## 2. One shared map

Do the chain's pre-reading yourself. Then launch one `scout` to map the code into a file in the run directory, recording what the chain's map contents name. Every claim needs a `file:line`.

Default to the strongest available model with high reasoning effort for a broad or uncertain map: a useful shared starting point saves each advisor from rediscovering the same context. Use the overlay’s model if named; otherwise a cheaper route is enough for a small, straightforward map when it can meet the same citation and coverage bar. Record why you chose the cheaper route or fell back from an unavailable model in chat and in the report’s roster section.

Advisors receive the map plus read access to the tree. The map is a starting point, not a boundary: a scout’s omission should not become a blind spot for the whole council. Focus the reading on the assignment; no full rescan is required.

## 3. Pass 1: independent candidates

Give every advisor the same brief: the map path, the agreed scope, the chain's brief extras, its focus or stance if the chain deals them, and the chain's candidate format. Tell advisors they may independently follow relevant paths within their assignment, correct the map's omissions or errors, and propose candidates the map missed. Ask them to verify claims against the source and cite `file:line` whether or not a path is on the map. Advisors do not see each other's output in this pass.

## 4. Merge

First check every `file:line` in the advisors' candidates: the file exists and has that line. Mark a claim whose citation does not resolve as unverified and do not count it as evidence; if it was the candidate's only evidence, ask that advisor for the right citation in pass 2. Why: in the first live run an advisor cited a test file that does not exist, and nothing caught it.

Deduplicate by the chain's duplicate rule. When two candidates target the same thing but differ in what they claim or recommend, keep both: that is a disagreement, not a duplicate. Build a matrix: one row per candidate, one column per advisor, holding that advisor’s strength or “not proposed” until pass 2.

## 5. Pass 2: cross-examination

Resume each advisor with selected candidates it did not propose, curated per `bc-council-mode`: usually up to five to bound reading, with named reasons if more can change the outcome. After pass 2, change each “not proposed” cell for a candidate that advisor never received to **unexamined**; it is neither a confirmation nor a dispute. For each relayed candidate, the advisor must answer one of:

- **Confirm** with a strength of its own, and a refinement wherever it has one: a corrected premise, a narrower or safer direction, or a sharper reproduction, each with `file:line` evidence.
- **Dispute** with code evidence (`file:line`) showing the problem is absent or the direction is wrong.
- **No view**, with a one-line reason.

In the relay, tell advisors they may independently follow relevant paths within the cross-exam assignment, including paths the map or candidate omitted. Ask them to verify claims against the source and cite `file:line` for corrections and refinements, not just give a verdict. Carry each refinement onto its candidate under the advisor's name ("<advisor>'s refinement: …"). Why: in the first two live reviews the most useful pass-2 work was one advisor correcting and narrowing the others' candidates; it did so unprompted, and an advisor that answers only "Confirm Strong" would lose it.

In the same relay, ask separately for **new in-scope leads** not covered by the relayed candidates. Use the chain's candidate format and evidence requirements for those leads; do not put them among the relay responses or bring out-of-scope findings into the matrix.

Before ranking, apply §4's citation checks and the chain's duplicate rule to the late leads against the existing rows and each other. Use only evidence that resolves and supports the claim; do not rank a new lead without it. Preserve the original pass-1 evidence, strengths and proposers. Add one row per distinct supported late lead with its source evidence and the strength of each seat that proposed it; label the other seats **unexamined** where they never reviewed it. No late response adds pass-1 credit.

Run a third pass only when already permitted by `bc-council-mode` and a dispute affects the ranking and advisor evidence could settle it. Do not add a call to get peer views on late leads.

Then rank by the chain's verdict rule, using the original roster size N for any agreement threshold. Do not change its verification steps. Never force agreement. An open dispute the code cannot settle becomes an owner decision, with each side's best evidence. Why: required consensus pushes advisors toward the safest candidate and loses the unusual finds that justify a council.

## 6. Report and cleanup

Produce the chain's report, showing each candidate's refinements under the advisor's name, with a short roster section: advisors, passes run, fallbacks. Follow the seat contributions and record reference in `bc-council-mode`’s Memo section at this report step, using the chain’s output rules. Then follow the chain's filing steps.

When the run ends, delete any `.git/council-<run-dir name>/` copy made for a sandboxed advisor (`rm -r .git/council-<run-dir name>/`).
