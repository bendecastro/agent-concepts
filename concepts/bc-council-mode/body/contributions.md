# Council seat contributions

The parent adds **Seat contributions** to the final report or memo, even if partial or degraded. Use a short table or equivalent with one entry per seat:

- Give a concrete example that mattered (candidate ID, permitted evidence and effect), or say whether nothing survived or evidence is missing.
- Show the same indicators for each seat: unique and corroborated pass-1 proposals, unique final Strong where applicable, later leads, cross-exam corrections/refinements and accuracy issues. Keep discovery separate from later review.
- Show attempts, fallbacks, elapsed time and cost. Include failed attempts and retries; label summed attempt time so it is not read as wall time. Mark unavailable or inapplicable data, and label known subtotals as partial rather than complete totals.

Use the existing reports, claim matrix, verification and harness records; no extra model calls or passes. Explain material differences in scope, assignments or evidence and telemetry coverage. No leaderboard or overall score; the council's ranking and verification rules stay unchanged.

## Lead attribution

Only the declared `newLeads` channel can introduce a distinct later lead. Match against existing rows and other leads before crediting it. For each distinct supported later-only row, record `pass1_seats: []` and null origin, with one `later_lead` per independent proposing seat. Equivalent evidence or repeat delivery by the same seat earns no extra event. A separate supported proposal by another seat matching an unrelayed earlier row gets one `cross_exam_confirmation` (raised unrelayed), not discovery credit. A supported refinement stays on the original claim with its own credit. Do not credit repetition or self-confirmation.

Record missing legacy channels, malformed entries and unsupported evidence as limitations without discarding unrelated valid work. For a distinct idea found outside `newLeads` (including undeclared properties and historical comments), flag it for follow-up in `limitations`, naming the seat and channel where safe. Do not create a row, rank it, grant discovery credit, or make another call. Keep excluded findings separate.

## Record destination

Check the report's output gate and the user's restrictions before writing either output. Do not copy secrets, sensitive locations, raw transcripts, payloads or private metadata into a wider audience; redact from both outputs as needed. Choose where to write `council-contributions.json` in this order:

1. **Security audit:** Only inside the approved audit run folder, after the Output gate; never commit the record. Do not use any of the other routes.
2. **Private, durable file report:** Beside the report if the sibling is private, safe and permitted.
3. **Versioned or temporary file report:** Use an authorized private, durable destination if configured (e.g. owner notes), in a directory specific to this run. No sibling next to the report.
4. **Otherwise:** Use the existing private run folder for chat reports, missing private durable destinations or unsafe/occupied sibling paths, unless the user or output gate forbids it.

For every route, resolve the destination before writing and keep it outside shared temporary storage and Git publication: outside the checkout or already ignored there, never tracked or left as an untracked checkout file. Never stage or commit the record. Create the record without clobbering an existing file; update only a record known to belong to this run. If the selected path is unusable, use the private run folder if permitted (security stays in its approved folder); if no safe path is allowed, omit the file and do not write or paste a substitute. Report the actual path or omission only where safe.

## Record v1

Use the keys below. `null` means unknown, withheld, or not applicable; say why where it affects interpretation. `[]` means a known empty list; `0` is a measured zero. For an incomplete but usable list, keep known entries and state the gap in `limitations`; do not turn it into a complete count. Withhold an entire row if even its existence is sensitive, and remove dangling references. Numbers are nonnegative; all text is brief and safe for this destination.

| Object | Fields |
| --- | --- |
| Record | `schema_version`: integer `1`; `council`: invoking council skill name; `scope`: short report scope or null; `limitations`: array of short strings (e.g. unavailable reports, uneven assignments, redactions or missing measurements); `candidates`: array of candidate objects or null; `seats`: array of seat objects or null. |
| Candidate | `id`: run-local stable string; `label`: short string or null; `pass1_seats`: array of proposing seat IDs, or null; `pass1_origin`: `unique`, `corroborated`, or null; `final_verdict`: the report's verdict/tier string or null (no final verdict or tier known or applicable); `evidence`: array of permitted source references or null. |
| Seat | `id`: run-local stable string; `profile`: profile name or null; `events`: array of event objects or null; `attempts`: array of attempt objects or null. |
| Event | `kind`: one of the values below; `candidate_id`: candidate ID or null for a seat-level event; `pass`: positive integer where the signal arose, or null if unknown; `detail`: short string explaining the signal and any observed effect on the report, or null; `evidence`: array of permitted source references or null. |
| Attempt | `pass`: positive integer; `attempt`: positive integer in order within this seat and pass; `status`: `completed`, `failed`, `interrupted`, or null; `fallback`: short label (e.g. `fresh-context` or `forked oracle`), `none`, or null; `reason`: short failure, retry or fallback reason, or null; `model`: effective model identifier or null; `thinking`: effective thinking level or null; `context_mode`: known mode (e.g. `fresh`, `fork`, `resume`) or null; `elapsed_ms`: elapsed milliseconds or null; `input_tokens`, `output_tokens`, `total_tokens`: reported token counts or null; `context_tokens`: end-of-attempt context size in tokens or null; `peak_context_tokens`: observed context peak in tokens or null; `cost_usd`: reported USD amount or null. |

- **Origins and outcomes.** Reuse the report/claim-matrix IDs (or assign opaque IDs once at merge and use them in both outputs). Keep one candidate per distinct deduplicated lead, not per mention; different claims about the same target may survive. `pass1_seats` records only independent pass-one proposals, not evidence copied from the shared baseline alone or a later relay. Count a pass-1 retry or fallback only when the retained context and timing show it did not see peers' findings. A fork started after any peer pass-1 result entered parent context is not independent; treat its repetitions as relays. One known proposer with complete relevant evidence is `unique`; at least two independent proposers is `corroborated`. Leave the origin null when missing evidence could change it, or for a later-only candidate (`pass1_seats: []` when known). Per-seat unique and corroborated proposals come from these rows; unique final Strong is the subset with `pass1_origin: "unique"` and the report's final `Strong` tier, only where that tier applies. A security queue rank or initial rating is not a final tier.
- **Events.** Discovery after pass 1: `later_lead` for a distinct candidate first raised in pass 2 or later, attached to the proposing seat with the candidate ID and pass. It never counts toward pass-1 origin. Cross-exam: `cross_exam_confirmation`, `cross_exam_correction`, `cross_exam_refinement`; attach to the seat doing the work and describe what changed (or did not). Accuracy of a seat's own claims: `confirmed` (claim held as stated), `corrected` (a material premise changed), `refuted` (claim did not hold), `bad_citation` (citation missing or does not support the claim), `uncertainty` (explicitly stated, not silence). Apply the chain's evidence and verification rules; a vote alone does not establish accuracy. Independence: `off_map` (concrete evidence beyond the shared baseline within scope), `map_correction` (corrects that baseline), `dissent`, `changed_view`. The baseline is the shared scout map, recon note/ledger or substantive brief the seat received; without one, omit the two map events. Unexamined or no-view is not dissent or confirmation. Record distinct observations per seat, candidate and kind, not repeat mentions. A correction can credit the correcting seat and register an accuracy outcome for the original seat; a lead can be both off-map and unique. Do not sum overlapping signals into a score.
- **Attempts.** Retain observed metadata from the harness result or run record when available; the report receipt alone may not include it. Include failed attempts, retries and fallbacks when known. A later attempt number denotes a retry within that pass. Do not infer the effective route, guess usage or repeat a cumulative run total as usage for each pass. If a counter is cumulative and the per-attempt amount is not known, leave it null. An estimated or placeholder $0 (including on a non-metered route) is not a measured zero: leave `cost_usd` null and state why in `limitations`. A skipped pass has no attempt row.

## Example

Both seats independently proposed C1. In pass 2 B rated A's C2 Strong with a narrower scope and raised a new lead, C3. No other seat examined C3, so its lone rating leaves it Speculative under the architecture chain's rule. Neither review changes pass-1 discovery credit.

| Seat | Pass 1 unique / corroborated / unique final Strong | Later leads | Cross-exam corrections / refinements; accuracy issues | Example | Attempts / fallbacks; summed attempt time; cost |
| --- | --- | --- | --- | --- | --- | --- |
| A | 1 / 1 / 1 | 0 | 0 / 0; none | Found a second cleanup path (C2, `importer.py:18`). | 2 / 0; 7.1 s; $0 measured |
| B | 0 / 1 / 0 | 1 | 0 / 1; none | Kept retry cleanup separate (C2, `importer.py:36`); found a duplicate header read (C3, `importer.py:54`). | 2 / 1; 9.4 s; cost and token usage unavailable |

```json
{
  "schema_version": 1,
  "council": "bc-council-improve-architecture",
  "scope": "Import and storage module review",
  "limitations": ["External runner did not report cost or token usage for seat B."],
  "candidates": [
    {"id":"C1","label":"Reuse row decoding","pass1_seats":["A","B"],"pass1_origin":"corroborated","final_verdict":"Strong","evidence":["store.py:42"]},
    {"id":"C2","label":"Share import cleanup","pass1_seats":["A"],"pass1_origin":"unique","final_verdict":"Strong","evidence":["importer.py:18"]},
    {"id":"C3","label":"Reuse header read","pass1_seats":[],"pass1_origin":null,"final_verdict":"Speculative","evidence":["importer.py:54"]}
  ],
  "seats": [
    {"id":"A","profile":"council-depth","events":[
      {"kind":"off_map","candidate_id":"C2","pass":1,"detail":"Found a second cleanup path outside the map.","evidence":["importer.py:18"]}
    ],"attempts":[
      {"pass":1,"attempt":1,"status":"completed","fallback":"none","reason":null,"model":"example/model-a","thinking":"low","context_mode":"fresh","elapsed_ms":5200,"input_tokens":2100,"output_tokens":480,"total_tokens":2580,"context_tokens":null,"peak_context_tokens":null,"cost_usd":0},
      {"pass":2,"attempt":1,"status":"completed","fallback":"none","reason":null,"model":"example/model-a","thinking":"low","context_mode":"resume","elapsed_ms":1900,"input_tokens":1100,"output_tokens":75,"total_tokens":1175,"context_tokens":null,"peak_context_tokens":null,"cost_usd":0}
    ]},
    {"id":"B","profile":"council-risk","events":[
      {"kind":"cross_exam_refinement","candidate_id":"C2","pass":2,"detail":"Keep retry cleanup separate; narrowed the Strong recommendation to successful imports.","evidence":["importer.py:36"]},
      {"kind":"later_lead","candidate_id":"C3","pass":2,"detail":"Found a duplicate header read; retained as Speculative.","evidence":["importer.py:54"]}
    ],"attempts":[
      {"pass":1,"attempt":1,"status":"completed","fallback":"none","reason":null,"model":"example/model-b","thinking":null,"context_mode":null,"elapsed_ms":6700,"input_tokens":null,"output_tokens":null,"total_tokens":null,"context_tokens":null,"peak_context_tokens":null,"cost_usd":null},
      {"pass":2,"attempt":1,"status":"completed","fallback":"fresh-context","reason":"Runner cannot resume.","model":"example/model-b","thinking":null,"context_mode":"fresh","elapsed_ms":2700,"input_tokens":null,"output_tokens":null,"total_tokens":null,"context_tokens":null,"peak_context_tokens":null,"cost_usd":null}
    ]}
  ]
}
```
