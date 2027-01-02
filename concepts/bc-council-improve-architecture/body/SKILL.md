---
name: bc-council-improve-architecture
description: "Run bc-improve-codebase-architecture through the advisor council: one scout maps the codebase, every available council advisor proposes and cross-examines deep-module candidates, and candidates are ranked by evidence-backed agreement before the normal report and grilling. Use when the user says bc-council-improve-architecture, council architecture review, or asks the council to review the codebase architecture. Pi only: runs on bc-council-mode, which needs the pi-subagents `subagent` tool."
---

# Council architecture review

This skill joins three skills and copies none. If any is not installed, stop: name what is missing and tell the user to install the Agent Concepts `bc-council-improve-architecture` pack. Load all three before starting:

- `bc-council-chain`: the council steps every chain shares (roster, shared map, pass 1, merge, pass 2, fallbacks, cleanup) and the parts a chain must define.
- `bc-improve-codebase-architecture`: inputs to read, candidate card fields, the visual report, grilling, and where chosen, rejected and remaining items are filed.
- `bc-council-mode`: how to brief, launch, relay to and resume advisors, and the pass cap.

Run the `bc-council-chain` steps in order. This file defines only the parts that recipe leaves to the chain. Where this file is silent, those three skills decide.

## Pre-reading and map

Pre-reading: the first step of `bc-improve-codebase-architecture`: read the glossary, decision records and architecture lines in the ideas file.

Map contents: modules, their interfaces, seams, call fan-in and fan-out, and places where one change touches many files.

Brief extras: the glossary and decision-record paths, and recorded rejections not to re-propose. No focuses or stances are dealt.

## Candidate format

Return each candidate as:

```
Candidate: <short name>
Module / seam: <affected module and seam>
Problem: <one or two sentences>
Direction: <recommended change>
Evidence: <file:line for every claim>
Strength: Strong | Worth exploring | Speculative
```

Duplicate rule: candidates that name the same module and seam with the same direction are one; a different direction is a disagreement.

## Agreement rule

Rank candidates by evidence, not by vote alone:

- **Strong:** more than half of N rate it Strong, and no advisor holds an unanswered evidence-backed dispute.
- **Worth exploring:** more than half of N confirm it at any strength, or it would be Strong but carries an open dispute.
- **Speculative:** half or fewer confirm it, with no dispute refuting it. Keep these: a find only one model sees is still worth listing.
- **Dropped:** a dispute shows with code evidence that the problem is absent, and no one answers it. List it in the report with the reason.

## Report and grilling

Produce the report `bc-improve-codebase-architecture` describes, with two additions per card: an agreement line (for example `3 of 4 Strong, 1 no view`) and any open dispute, plus the shared report additions from `bc-council-chain` §6. Then hand over to that skill's grilling and filing steps unchanged, except that a work item filed from this review gets the header lines `Kind: architecture` and `Source: bc-council-improve-architecture`, so tools that list work items can filter the ones it filed.

When the review ends, do `bc-council-chain`'s cleanup.
