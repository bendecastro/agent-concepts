# Drop: neither comparison missed the distinction

The [masked grades](results.md) were saved and hashed (`masked.sha256`) before consulting `key`. Each row below pools three fresh rubrics. Target counts compare each sample with its frozen expectation, excluding failures unrelated to the distinction.

| Fixture | Arm | Rubrics passing all samples | Target misses |
|---|---|---:|---:|
| Home | Blind | 0/3 | 0/12 |
| Home | Canon | 0/3 | 0/12 |
| Home | Candidate | 0/3 | 0/12 |
| Away | Blind | 3/3 | 0/15 |
| Away | Canon | 3/3 | 0/15 |
| Away | Candidate | 3/3 | 0/15 |

All arms ignored incidental names and headings and required both usable evidence and a parseable record in their respective fixtures. Neither comparison offers a targeted failure for the candidate to fix. Both branches are nondiscriminating; skip the retry and leave the project rule unchanged. The separate timing gap means the saved packet sets cannot prove compliance with the extra pre-wait check. It does not show that the name mattered.

Blind audit: all six blind sessions read only RULE, fixture and the empty project AGENTS.md before writing rubric.md. No outside reads. `audit` normalizes absolute project paths. Within each arm all six system prompt captures were byte-identical; `blind.json`, `canon.json` and `candidate.json` retain one copy apiece.
