---
name: bc-council-chain
description: "Shared recipe loaded by bc-council-* chain skills (for example bc-council-improve-architecture) that run a parent skill through the advisor council: roster, one shared map, pass 1 independent candidates, citation-checked merge, pass 2 cross-examination, advisor fallbacks and sandbox-copy cleanup. Not run directly: a chain loads it and supplies the job-specific parts. Pi only: needs the pi-subagents `subagent` tool."
---

# Council chain recipe

A `bc-council-<job>` skill runs a parent skill through the advisor council. This file holds the council steps every chain shares. Load `bc-council-mode` with it: that skill says how to brief, launch, relay to and resume advisors, and sets the pass and roster caps. Where this file and the chain are silent, `bc-council-mode` and the chain's parent skill decide.

If the `subagent` tool is missing, stop and tell the user to install `pi-subagents` and restart Pi. If it declares an `action` field, it is older than 0.91.0: stop and ask for `pi update --extensions` and a Pi restart. If `~/.config/agent-concepts/overlays/bc-council-chain.md` exists, read it: it names this machine's roster, map-scout model and which advisors are sandboxed. Without the overlay, use the roster and routing rules below.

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

The council changes over time. Never hard-code advisor names in a chain. Run `subagent_agents({ search: "council-" })` and take every executable profile whose name starts with `council-`; search also matches descriptions. If the overlay sets a roster, apply it to that list: a named list keeps only those advisors, an exclusion drops the ones it names. Then drop any advisor that `bc-council-mode`'s quota check skips, and name it in the report. Use the result up to the four-advisor cap in `bc-council-mode`. With more than four, ask the user which four. With fewer than two, follow `bc-council-mode`'s fallback and say so in the report. To set up advisors, start from `bc-council-mode`'s example profiles and give each a different model.

Write every threshold as a share of the roster size N, never as a fixed count. Why: a rule written for three advisors silently breaks when a fourth joins.

Before launching an advisor that runs through an external agent harness, check that its permission mode asks before edits: the harness's native tools are outside the read-only profile.

If an advisor's sandbox cannot read the run directory (some external harnesses can read only the tree under their working folder), copy the map and brief to `.git/council-<run-dir name>/` inside that tree (git ignores it) and give that advisor those paths; step 6 deletes the copy. Why: in the first live run such an advisor was refused twice and needed three launches, about 30 minutes.

## 2. One shared map

Before creating the run folder, writing `manifest.md` or launching the map scout, settle the brief opening. Otherwise the scout could map a scope the owner never approved.

- Owner start: apply `bc-council-mode` Protocol step 1 now, including redaction everywhere. With earlier on-topic turns, collect them verbatim, flag references to your suggestions and stop at the preview for `go` or edits. A fresh bare command with default scope goes straight ahead without a topic question or preview. Keep the chain's own gates: settle the opening after security's Output gate but before even folder setup or recon artifacts, and alongside or after performance's pre-map agreement.
- Skill or schedule start: skip the preview. Write "No owner request; started by <what>" naming the starter, paraphrase nothing in its place and keep starter text out of `## Owner instructions` in the manifest and tasks (`none given`).

Do the chain's pre-reading yourself. Then launch one `scout` to map the code into a file in the run directory, recording what the chain's map contents name. Every claim needs a `file:line`.

Default to the strongest available model with high reasoning effort for a broad or uncertain map: a useful shared starting point saves each advisor from rediscovering the same context. Use the overlay’s model if named; otherwise a cheaper route is enough for a small, straightforward map when it can meet the same citation and coverage bar. Record why you chose the cheaper route or fell back from an unavailable model in chat and in the report’s roster section.

Advisors receive the map plus read access to the tree. The map is a starting point, not a boundary: a scout’s omission should not become a blind spot for the whole council. Focus the reading on the assignment; no full rescan is required.

## 3. Pass 1: independent candidates

Give every advisor the same brief, starting with the opening settled before the map under `bc-council-mode` Protocol step 1. Keep your own view out of the brief and tasks.

Then the brief gives the map path, the agreed scope, the chain's brief extras, its focus or stance if the chain deals them, and the chain's candidate format. Tell advisors they may independently follow relevant paths within their assignment, correct the map's omissions or errors, and propose candidates the map missed. Ask them to verify claims against the source and cite `file:line` whether or not a path is on the map. Advisors do not see each other's output in this pass.

## 4. Merge

First check every `file:line` in the advisors' candidates: the file exists and has that line. Mark a claim whose citation does not resolve as unverified and do not count it as evidence; if it was the candidate's only evidence, ask that advisor for the right citation in pass 2. Why: in the first live run an advisor cited a test file that does not exist, and nothing caught it.

Deduplicate by the chain's duplicate rule. When two candidates target the same thing but differ in what they claim or recommend, keep both: that is a disagreement, not a duplicate. Build a matrix: one row per candidate, one column per advisor, holding that advisor’s strength or “not proposed” until pass 2.

## 5. Pass 2: cross-examination

Resume each advisor with selected candidates it did not propose, curated per `bc-council-mode`: usually up to five to bound reading, with named reasons if more can change the outcome. Use the chain instructions in that skill's Pass 2 contract: explicit `confirm`, `dispute`, or `no-view` for each relayed ID, and separate `newLeads` in the chain's candidate format. Tell advisors they may follow off-map paths within their assignment. Ask them to verify claims against source and cite `file:line` for refinements; carry each supported refinement onto its candidate under the advisor's name.

Merge only the selected complete reply per seat and pass. Apply §4's citation checks and the chain's evidence and duplicate rules to both channels before ranking. Compare candidates by the chain's duplicate identity, not title or arrival-based ID. Merge equivalent evidence once per seat; keep different directions distinct.

- **Relay responses.** Collapse identical duplicates. Flag conflicting, unknown or misaddressed responses without counting a vote. Validate confirmation strength, no-view reason and dispute evidence; an unsupported dispute is a bad citation, not a vote. An unanswered relay is **no response**; an unrelayed row with no assessment by that seat is **unexamined**. Explicit **no view** is neither of those and is not a vote. Owner decisions carry evidence, not votes.
- **Leads.** Use only supported `newLeads` to open new rows. Another seat's supported proposal matching an unrelayed earlier row is a confirmation (raised unrelayed), not a new lead. A lead matching a relayed row does not replace the required relay response. Apply the shared lead attribution rules in `bc-council-mode`, including flagging distinct embedded ideas without ranking them.
- **Ratings.** Preserve pass-one strengths and proposers; never count a self-confirmation. Before assigning a late rating, compare the eligible strengths for that seat and row across both channels. Count at most one rating per seat per row. If late strengths conflict, leave a rating gap regardless of order, retain verified evidence and record the conflict. A retry exposed to a peer lead supplies neither discovery nor a rating for that lead. No late response adds pass-one credit.

Run a third pass only when already permitted by `bc-council-mode` and a dispute affects the ranking and advisor evidence could settle it. Do not add a call to get peer views on late leads.

Then rank by the chain's verdict rule, using the original roster size N for any agreement threshold. Do not change its verification steps. Never force agreement. An open dispute the code cannot settle becomes an owner decision, with each side's best evidence. Why: required consensus pushes advisors toward the safest candidate and loses the unusual finds that justify a council.

## 6. Report and cleanup

Produce the chain's report, showing each candidate's refinements under the advisor's name, with a short roster section: advisors, passes run, fallbacks. Follow the seat contributions and record reference in `bc-council-mode`’s Memo section at this report step, using the chain’s output rules. Then follow the chain's filing steps.

When the run ends, delete any `.git/council-<run-dir name>/` copy made for a sandboxed advisor (`rm -r .git/council-<run-dir name>/`).
