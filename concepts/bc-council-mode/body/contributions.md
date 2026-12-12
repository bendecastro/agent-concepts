# Council seat contributions

The parent adds a **Seat contributions** section to the final report or memo, including a partial or degraded one. Give each seat a short entry with the concrete lead, corroboration, correction or other contribution that mattered (candidate ID and permitted evidence); if no contribution survived or the seat's evidence is missing, say which. Separate discoveries from later review and name material changes or caveats. Use the existing reports, claim matrix, verification and harness records; no extra model calls or passes. The council's ranking and verification rules stay unchanged.

Write `council-contributions.json` beside a file report, or in the existing private run folder for a chat report. Check the report's output gate and the user's restrictions first. Do not copy secrets, sensitive locations, raw transcripts, payloads, or private metadata into a wider audience; redact from both outputs as needed. Do not expose a record through shared temp storage, commit it just because the report is committed, or overwrite another run's record. If the sibling path is unsafe or disallowed, use the existing private run folder only if authorized. For a security audit use only the approved audit run folder, after the Output gate; never commit the record. If no file is allowed, do not write or paste a substitute elsewhere; note the omission only where safe.

## Record v1

Use the keys below. `null` means unknown, withheld, or not applicable; say why where it affects interpretation. `[]` means a known empty list; `0` is a measured zero. For an incomplete but usable list, keep known entries and state the gap in `limitations`; do not turn it into a complete count. Withhold an entire row if even its existence is sensitive, and remove dangling references. Numbers are nonnegative; all text is brief and safe for this destination.

| Object | Fields |
| --- | --- |
| Record | `schema_version`: integer `1`; `council`: invoking council skill name; `scope`: short report scope or null; `limitations`: array of short strings (e.g. unavailable reports, uneven assignments, redactions or missing measurements); `candidates`: array of candidate objects or null; `seats`: array of seat objects or null. |
| Candidate | `id`: run-local stable string; `label`: short string or null; `pass1_seats`: array of proposing seat IDs, or null; `pass1_origin`: `unique`, `corroborated`, or null; `final_verdict`: the report's verdict/tier string or null (no final verdict or tier known or applicable); `evidence`: array of permitted source references or null. |
| Seat | `id`: run-local stable string; `profile`: profile name or null; `events`: array of event objects or null; `attempts`: array of attempt objects or null. |
| Event | `kind`: one of the values below; `candidate_id`: candidate ID or null for a seat-level event; `pass`: positive integer where the signal arose, or null if unknown; `detail`: short string explaining the signal and any observed effect on the report, or null; `evidence`: array of permitted source references or null. |
| Attempt | `pass`: positive integer; `attempt`: positive integer in order within this seat and pass; `status`: `completed`, `failed`, `interrupted`, or null; `fallback`: short label (e.g. `fresh-context` or `forked oracle`), `none`, or null; `reason`: short failure, retry or fallback reason, or null; `model`: effective model identifier or null; `thinking`: effective thinking level or null; `context_mode`: known mode (e.g. `fresh`, `fork`, `resume`) or null; `elapsed_ms`: elapsed milliseconds or null; `input_tokens`, `output_tokens`, `total_tokens`: reported token counts or null; `context_tokens`: end-of-attempt context size in tokens or null; `peak_context_tokens`: observed context peak in tokens or null; `cost_usd`: reported USD amount or null. |

- **Origins and outcomes.** Reuse the report/claim-matrix IDs (or assign opaque IDs once at merge and use them in both outputs). Keep one candidate per distinct deduplicated lead, not per mention; different claims about the same target may survive. `pass1_seats` records only independent pass-one proposals, not evidence copied from the shared map alone or a later relay. One known proposer with complete relevant evidence is `unique`; at least two independent proposers is `corroborated`. Leave the origin null when missing evidence could change it, or for a later-only candidate (`pass1_seats: []` when known). Per-seat unique and corroborated proposals come from these rows; unique final Strong is the subset with `pass1_origin: "unique"` and the report's final `Strong` tier, only where that tier applies. A security queue rank or initial rating is not a final tier.
- **Events.** Cross-exam: `cross_exam_confirmation`, `cross_exam_correction`, `cross_exam_refinement`; attach to the seat doing the work and describe what changed (or did not). Accuracy of a seat's own claims: `confirmed` (claim held as stated), `corrected` (a material premise changed), `refuted` (claim did not hold), `bad_citation` (citation missing or does not support the claim), `uncertainty` (explicitly stated, not silence). Apply the chain's evidence and verification rules; a vote alone does not establish accuracy. Independence: `off_map` (concrete evidence beyond the map within scope), `map_correction`, `dissent`, `changed_view`. Unexamined or no-view is not dissent or confirmation. Record distinct observations per seat, candidate and kind, not repeat mentions. A correction can credit the correcting seat and register an accuracy outcome for the original seat; a lead can be both off-map and unique. Do not sum overlapping signals into a score or treat different scopes, assignments, passes, evidence bars or telemetry definitions as directly comparable.
- **Attempts.** Use observed metadata for each attempt, including failed attempts, retries and fallbacks when known. A later attempt number denotes a retry within that pass. Do not infer the effective route, guess usage or repeat a cumulative run total as usage for each pass. If a counter is cumulative and the per-attempt amount is not known, leave it null. A skipped pass has no attempt row.

## Example

The review has two independent proposals for one lead. One seat also found a separate lead, whose scope the other seat narrowed in pass two. The later correction does not change discovery credit.

```json
{
  "schema_version": 1,
  "council": "bc-council-improve-architecture",
  "scope": "Import and storage module review",
  "limitations": ["External runner did not report usage for seat B."],
  "candidates": [
    {"id":"C1","label":"Reuse row decoding","pass1_seats":["A","B"],"pass1_origin":"corroborated","final_verdict":"Strong","evidence":["store.py:42"]},
    {"id":"C2","label":"Share import cleanup","pass1_seats":["A"],"pass1_origin":"unique","final_verdict":"Strong","evidence":["importer.py:18"]}
  ],
  "seats": [
    {"id":"A","profile":"council-depth","events":[
      {"kind":"off_map","candidate_id":"C2","pass":1,"detail":"Found a second cleanup path outside the map.","evidence":["importer.py:18"]}
    ],"attempts":[
      {"pass":1,"attempt":1,"status":"completed","fallback":"none","reason":null,"model":"example/model-a","thinking":"low","context_mode":"fresh","elapsed_ms":5200,"input_tokens":2100,"output_tokens":480,"total_tokens":2580,"context_tokens":null,"peak_context_tokens":null,"cost_usd":0},
      {"pass":2,"attempt":1,"status":"completed","fallback":"none","reason":null,"model":"example/model-a","thinking":"low","context_mode":"resume","elapsed_ms":1900,"input_tokens":1100,"output_tokens":75,"total_tokens":1175,"context_tokens":null,"peak_context_tokens":null,"cost_usd":0}
    ]},
    {"id":"B","profile":"council-risk","events":[
      {"kind":"cross_exam_refinement","candidate_id":"C2","pass":2,"detail":"Keep retry cleanup separate; narrowed the Strong recommendation to successful imports.","evidence":["importer.py:36"]}
    ],"attempts":[
      {"pass":1,"attempt":1,"status":"completed","fallback":"none","reason":null,"model":"example/model-b","thinking":null,"context_mode":null,"elapsed_ms":6700,"input_tokens":null,"output_tokens":null,"total_tokens":null,"context_tokens":null,"peak_context_tokens":null,"cost_usd":null},
      {"pass":2,"attempt":1,"status":"completed","fallback":"fresh-context","reason":"Runner cannot resume.","model":"example/model-b","thinking":null,"context_mode":"fresh","elapsed_ms":2700,"input_tokens":null,"output_tokens":null,"total_tokens":null,"context_tokens":null,"peak_context_tokens":null,"cost_usd":null}
    ]}
  ]
}
```
