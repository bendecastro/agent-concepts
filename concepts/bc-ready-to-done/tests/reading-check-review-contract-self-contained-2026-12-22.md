# Job contract reading check, 2026-12-22

Compared the shipped profiles and `review-contract.md` to the Jobs lists, the docs review output and `bc-code-review` § Two-axis diff review. Planner and worker line 15 allow the first-line skills before the narrow read list; planner line 20 still matches Jobs verbatim. The high-risk auditor block in Select, classify, and claim has no load. The driver supplies the review contract to both skill-free jobs.

| Pointer search (`rg -ni 'load|follow|use|run'` plus skill names) | Disposition |
| --- | --- |
| 7, 125 review scope | Driver passes blocking and repeat scope. |
| 57 design and architecture | Vocabulary, deletion test and severity inline; deeper work is a separate issue. |
| 59 docs | Three checks and reporting tags inline, no rewrite. |
| 95 untested | Inline; reference only. |
| 97 capture | Driver reserves and saves replies. |
| 129 plan check | Driver passes review and safety text to a different job. |

| Review rule | Disposition in contract |
| --- | --- |
| Pin inputs, exclude reasoning, independent axes | Inline, Driver-materialized packet and Review tiers. |
| Blocking scope | Passed by driver, line 7. |
| Spec requirements and hunk | Inline 41, citation added 47. |
| Level 2 domain, evidence and weakening | Added 49. |
| Silent signals | Added 47. |
| Test levels record, skips and risk line | Added 49. |
| Not applicable | Added 49; not for rules. |
| Level 3 proof audit | Added 49. |
| Standards smells, test quality and layout, data limits, summary verification | Inline 43, 57, 59; added 51–53. |
| Weight of additions | Added 53. |
| Instruction counts and portability | Added 51. |
| Severity, evidence, missing evidence | Inline Output, added 53. |
| Separate reports | Inline Review tiers and Output axis fields. |
| Merge danger line | Not needed: drain strict JSON permits no extra fields; driver classifies risk before assignment. |
| Role format | Inline Output supersedes Markdown. |
| Untested and severity ceiling | Inline 95, added 49, 53. |
| Findings not obligations, overclaiming | Added 53; fixer choices belong to driver. |
| Complexity score and gate | Added 53; implementing an owner-requested gate is not read-only work. |
| Guard reachability, injected states and remedies | Inline 61, including tracing production callers. |

Limits: reading check, not a live reviewer run. No change to tool budgets or builder contract.
