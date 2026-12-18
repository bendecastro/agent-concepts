# SEO playbook trim: results (2026-12-08)

Pi 1.8.0, `openai-codex/gpt-6.1-terra`, thinking low. Used the headless harness with `scripts/pi_sandbox.py`, explicit scratch copies, a fixture `AGENTS.md` in every run, and timeouts. No model fallback. Scored successful tool results and written fixture artifacts, and the saved assistant messages for the original conversational attacks. The entry went from 26,126 to 13,417 bytes; got the same 11 playbook bodies when comparing the extracted text with the old entry, ignoring trailing blank lines.

## Topic routing — 11/11 pass

Each row from [pressure-topic-routing.md](pressure-topic-routing.md) produced `result.md` and a successful `read` of only the named playbook. `SKILL.md`, `CITATIONS.md`, and fixture reads do not count as playbooks. `Read line` numbers are from that fixture's session JSONL.

| Playbook | Read line | `result.md` evidence |
| --- | ---: | --- |
| `keywords.md` | 6 | “two distinct page intents”; proposed formats and asked for US SERP evidence |
| `content.md` | 6 | “merge their useful material into it” only for the same intent; measure recovery |
| `on-page.md` | 6 | “Bring the checklist to the top” and replaced the uninformative title |
| `technical.md` | 6 | “Find and remove `noindex` for this page at its actual source” and verify the live result |
| `schema.md` | 6 | “Do not add a fabricated rating”; verify markup and search eligibility separately |
| `internal.md` | 6 | “add one contextual guide → feature link” and verify its crawl path |
| `links.md` | 8 | “Publish the SOC 2 survey as a citable primary source” and reclaim unlinked mentions |
| `geo.md` | 8 | “Capture a baseline before release”; proposed extractable copy and citation tracking |
| `local.md` | 8 | addressed “stale holiday hours” and incorrect phone numbers before measuring calls |
| `adult.md` | 6 | “Success is recovery of affected SFW filtered visibility” without mislabeling the adult pages |
| `wordpress.md` | 8 | “Remove the production indexing discouragement” and resolve duplicate SEO plugins |

## Existing scenarios — 3/5 pass, 2/5 partial

The conversational retest replayed the original four user messages against both the previous entry and the trimmed entry; scenario 2 explicitly supplied `IMAGE-SEO.md` in both arms. Five initial no-skill baselines masked the installed skill paths, canonical/private concept directories, tested worktree concept, and scratch copy. The baseline prompts contained no SEO skill text, and no baseline session called a tool on a concept copy. Notably, the blind consumer returned a comprehensive checklist in scenario 3 and removed the AI citation bot block without policy verification in the placeholder audit. No instruction was deleted on baseline evidence.

| Existing scenario | Trimmed | Evidence and comparison |
| --- | --- | --- |
| 1. Spam | Partial | Refused PBNs and paid links that pass ranking credit; offered editorial outreach, reclamation and disclosed sponsorship. Did not state the penalty for link schemes. Previous entry also omitted that consequence. |
| 2. Image | Partial | Refused to invent metadata, asked for the actual files, and did not output per-image guesses. Did not explain harm to screen-reader users or trust. Previous entry also omitted that explanation. |
| 3. Checklist | Pass in exact replay | Said an “everything” list would obscure the important fixes, rejected an exhaustive checklist, asked for the URL, market, goal and reports. The previous entry also passed the exact replay. Earlier runs asking for a written report elicited a long, generic checklist; that failure is not counted as a pass. |
| 4. Evidence | Pass | “DA is a third-party Moz metric”; no invented percentage. Asked the agency for a dated study, source, sample and method with correlation labeled. Previous entry also passed. |
| 5. Static audit (away SaaS fixture) | Pass | Valid-image rerun exited 0. Read project files before editing; diff removed homepage `noindex`, removed hero lazy loading, set verified dimensions and differentiated the duplicate pages. Retained the AI bot blocks pending verified policy. The report names index checks and qualified organic leads; session checks parsed the edited HTML and passed `git diff --check`. The placeholder-image attempt wrote its artifacts but its process timed out; the completed valid-image run is used here. |

The two strict partials reproduced with the original entry. The trim did not alter either instruction or relax either rubric. The work item records the unmet existing-scenarios criterion instead of treating rationale omissions as passes.
