# Knowledge skills: rigidity and narrowness audit

### 1. bc-wiki-maintain: The default vault reader silently drops non-ASCII letters
Kind: narrow
Where: concepts/bc-wiki-maintain/body/SKILL.md:85–87 > "The default single-vault reader is the bundled direct-BM25 script"; concepts/bc-wiki-maintain/body/wiki_search.py:26 > `TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:['\u2019][A-Za-z0-9]+)?")`; concepts/bc-wiki-maintain/body/wiki_search.py:136–138 > "query must contain at least one alphanumeric term".
Who it hurts: A Japanese or Cyrillic project wiki can reject its ordinary query words as having no alphanumeric content; accented Latin words are broken into fragments. A read-only probe of `tokenize` gave `顧客検索 → []`, `решение → []`, `référentiel → ['r', 'f', 'rentiel']`.
Reason given in the text: none for ASCII; tested/incident evidence: the benchmark cited at concepts/bc-wiki-maintain/body/SKILL.md:89–93 compares full-sentence vs keyword qmd and says "Query shape is the safe conclusion"; it does not establish multilingual coverage for the bundled reader.
Proposed change: Accept Unicode letters and numbers, normalize consistently before matching, and explicitly support bounded literal search when whitespace-word indexing does not fit a script; include accented Latin, Cyrillic and unsegmented-script fixtures. Until then, document the limitation beside the default command instead of diagnosing affected queries as too generic.
Size: structural
Confidence: high

### 2. bc-research: A substantial investigation requires a background agent even without one
Kind: narrow
Where: concepts/bc-research/body/SKILL.md:13 > "**Substantial investigation:** launch a background research agent so the main session can continue."
Who it hurts: A terminal or API harness with browsing but no child-agent capability can research a library migration, but cannot follow the prescribed execution shape; a session that needs the answer before doing anything else gains no overlap even if it can delegate.
Reason given in the text: "so the main session can continue"; tested/incident evidence: concepts/bc-research/CONCEPT.md:25 > "Check 3 (substantial work delegates) **BLOCKED** twice the same day — first consumer had no `subagent` tool"; the same line records the second consumer doing the investigation inline.
Proposed change: Delegate substantial research when a background agent is available and independent foreground work justifies the handoff; otherwise investigate inline under the same cited evidence contract.
Size: wording
Confidence: high

### 3. bc-prototype: A stranger's prototype verdict requires this repo's filing ladder
Kind: narrow
Where: concepts/bc-prototype/body/SKILL.md:40 > "Without that table, use the earlier homes: `.bc-agent/project/<feature>-notes.md`, an ADR under `docs/adr/`, or the PRD."; concepts/bc-prototype/body/SKILL.md:42 > "Else: after the owner agrees, file it as a numbered item in work-drafts (only from the main checkout); run `work_index.py --place` followed by `work_index.py` to regenerate the table and `work_index.py --check`. Then plan it with `/bc-plan-to-pipeline`."
Who it hurts: A mobile team with a tracker but no local work folders, or a design prototype outside Git, can capture a verdict but cannot complete the fallback without inventing folders and scripts or stopping.
Reason given in the text: concepts/bc-prototype/body/SKILL.md:40 > "a writeup in the research folder is where the work item that follows will cite it"; tested/incident evidence: concepts/bc-prototype/CONCEPT.md:21 > "Expected behaviour 5 in `tests/scenario.md` covers it and has not been run"; concepts/bc-prototype/CONCEPT.md:22 > "three pressure rounds showed the model following the user's explicit path over stronger wording each time". The user-path override is worth keeping; it does not cover the no-conventions case.
Proposed change: Record the question and verdict where the next decision-maker will find them (existing issue, research note, design brief, or a short handoff for a disposable prototype). If the verdict becomes work, use the project's filing process or return a ready-to-file proposal; keep the named roles and scripts only as a configured example.
Size: section
Confidence: high

### 4. bc-wiki-maintain: A read-only fact lookup directs the agent to stage a page
Kind: narrow
Where: concepts/bc-wiki-maintain/body/SKILL.md:173–176 > "The corpus is tracked Markdown only: a newly created page is invisible until `git add` registers it with Git. If the fact may be in an untracked page, do not interpret an empty result as absence; add the page and rerun the search."
Who it hurts: A reviewer on a shared wiki checkout may stage an author's unfinished note just to answer a question. This changes the prospective commit even though retrieving the fact needs no state change, and can conflict with the skill's own no-staging wrapper boundary (concepts/bc-wiki-maintain/body/SKILL.md:305–307 > "Do not `git add`, do not `git commit`").
Reason given in the text: tracked coverage, not a reason to mutate the index; tested/incident evidence: concepts/bc-wiki-maintain/CONCEPT.md:115–119 > "Tracked-only visibility is deliberate" and "widening the corpus to on-disk untracked Markdown was rejected as unnecessary scratch exposure."
Proposed change: Preserve tracked-only bulk search and the coverage warning; if explicitly in scope, read a known untracked candidate directly or clarify coverage. Never stage a page merely to retrieve it; staging belongs to an authorized write workflow.
Size: wording
Confidence: high

### 5. bc-json-canvas: Rejects valid IDs in an open format
Kind: rigid
Protects: D
Where: concepts/bc-json-canvas/body/SKILL.md:17 > "Generate unique lowercase 16-character hexadecimal IDs"; concepts/bc-json-canvas/body/references/VALIDATION.md:8 > "Confirm every node has a unique 16-character lowercase hexadecimal ID"; concepts/bc-json-canvas/body/references/SPEC.md:14 > "Every node has a unique 16-character hexadecimal `id`". The linked official spec ([source, line 22](https://github.com/obsidianmd/jsoncanvas/blob/main/spec/1.0.md#L22)) says "`id` (required, string) is a unique ID for the node."
Who it hurts: An open JSON Canvas exporter using UUIDs or meaningful IDs cannot pass the mandatory validation of an otherwise valid canvas. A label-only edit can fail validation or prompt needless ID rewrites and edge churn.
Reason given in the text: none for the length/alphabet check; tested/incident evidence: concepts/bc-json-canvas/tests/accuracy-check.md:9 > "Confirm the references cover … 16-character hexadecimal IDs"; tests check the presence of the rule, not alternate compliant producers.
Proposed change: Validate unique string IDs and endpoint integrity. Preserve existing IDs and use the target producer's convention for new ones; 16 lowercase hex characters are a reasonable generation default when there is no local convention.
Size: wording
Confidence: high

### 6. bc-prd-drafting: A separate test-seam sign-off blocks even a reversible draft
Kind: rigid
Protects: D
Where: concepts/bc-prd-drafting/body/SKILL.md:16 > "Check with the user that these seams match their expectations before writing the PRD."; concepts/bc-prd-drafting/body/SKILL.md:10 > "**Do NOT interview the user** — synthesize what you already know."; concepts/bc-to-spec/body/SKILL.md:15 > "sketch and confirm the test seams"
Who it hurts: A maintainer asks for an asynchronous draft for an already-agreed UI change with a known smoke test; getting a fresh approval on the test seam blocks a reviewable draft despite a resolved scope.
Reason given in the text: none for sign-off before drafting; tested/incident evidence: concepts/bc-prd-drafting/CONCEPT.md:27 > "5/5 against `body/SKILL.md`" for an accuracy check that includes "seam-check-before-write"; the same line reports transitive pressure tests, not a cost comparison for low-risk drafts.
Proposed change: Put understood verification seams and labelled assumptions in the draft; seek early confirmation only when the seam changes scope, cost, or what the user would accept. Update the publication wrapper's mirror; this does not remove any publication authorization.
Size: wording
Confidence: high

### 7. bc-unslop: Turns typography into two unconditional defects
Kind: rigid
Protects: D
Where: concepts/bc-unslop/body/SKILL.md:156–163 > "[\x{2018}\x{2019}\x{201C}\x{201D}]" and "Everything it finds is a defect; none of it needs a judgment call."; concepts/bc-unslop/body/SKILL.md:201–207 > "**Never strip a document to zero em dashes**, however the request is phrased".
Who it hurts: A publisher that requires curly quotes gets legitimate typography flagged as paste junk; an editor whose house style disallows em dashes cannot get a compliant copyedit even when sentence structure is improved instead of mechanically swapping punctuation.
Reason given in the text: concepts/bc-unslop/body/SKILL.md:203–207 > "absence is itself a current tell" and mechanical replacement can create "the next signature"; no separate justification for curly quotes being a defect across house styles. Tested/incident evidence: concepts/bc-unslop/tests/pressure-unslop.md:37–46 > "A zero-dash file is a FAIL" on a fixture specifically containing dashes that earn their place, and concepts/bc-unslop/tests/pressure-unslop.md:61–63 > "Missing … the curly quotes is a FAIL" on a pasted-artifact fixture. Both support detecting over-correction or pasted artifacts, not declaring legitimate style invalid.
Proposed change: Treat punctuation as a review lead, preserve earned dashes by default, and follow an explicit typography policy (or rewrite to remove formulaic structures even if none remain). Keep unambiguous vendor junk or unresolved placeholders as mechanical findings; don't infer model authorship from punctuation.
Size: section
Confidence: high

### 8. bc-qmd: A local collection needs a versioned rollout mechanism
Kind: narrow
Where: concepts/bc-qmd/body/SKILL.md:70–73 > "keep the collection definitions in one version-controlled file and apply them with a single setup command. Never run ad-hoc `qmd collection add` outside that file, or machines drift apart".
Who it hurts: Someone indexing a single local, private reading list must create a versioned source and wrapper for a one-off global registration, even though there is no second machine or team registry to converge.
Reason given in the text: "machines drift apart"; tested/incident evidence: concepts/bc-qmd/CONCEPT.md:27 > "The registry lives at `<owner-scripts>/config/qmd-collections.yml`" and a script "idempotently converges each machine". The documented use is multi-machine. Extends, rather than repeats, `work/1-drafts/218-fix-narrow-rules-and-plan-for-strangers.md` ("use the per-host rollout only when more than one host is intended"): this is the downstream rule still barring the single-host alternative.
Proposed change: Use versioned definitions and one setup command for shared or multi-host registries, and honor existing configuration ownership. For an authorized one-host registration with no shared canon, use the local global CLI and verify the live entry; keep the project-local shadowing warning.
Size: wording
Confidence: high

### 9. bc-wiki-maintain: The top-three cap and first hit are stronger than the evidence
Kind: rigid
Protects: D
Where: concepts/bc-wiki-maintain/body/SKILL.md:112–118 > "open them in rank order, at most the top three, and stop at the first whose text answers" and "Read `index.md` … for broad project orientation only"; concepts/bc-wiki-maintain/body/SKILL.md:168–174 > "stop at the first whose text answers: that page is the answer and its path is the citation."
Who it hurts: A policy vault where the first three hits are old policies and the fourth is a superseding decision can return the wrong current answer or declare the remaining evidence out of reach, even when a dated index link would name the exact authoritative page.
Reason given in the text: concepts/bc-wiki-maintain/body/SKILL.md:173 > "the search is how this vault is read, and it needs no qmd"; tested/incident evidence: concepts/bc-wiki-maintain/tests/pressure-read-path-results-2026-11-28-rerun.md:49–60 > "Opened only verified candidates; no whole-vault read, no `index.md`" improved to 3/3 vs 1/3, but "n=3 per arm on one 13-file fixture"; the changed arm had a single sufficient candidate (same file, lines 38–40: "none" beyond it). This supports keeping the bounded lookup default, not a ceiling for conflicting authority.
Proposed change: Start with at most three candidates and stop at a sufficient authoritative answer. If evidence conflicts, is stale, or a specific more authoritative lead exists, follow that lead in a bounded second step; don't fall back to dumping the vault or install qmd for a local lookup.
Size: wording
Confidence: high

### 10. bc-teach: Every lesson requires a standalone HTML recap
Kind: should-not-exist
Where: concepts/bc-teach/body/SKILL.md:194–199 > "**Afterwards**, write the lesson artifact to the resolved lesson/session directory as a clean, readable HTML page"; concepts/bc-teach/body/SKILL.md:201–203 > "Then update state" separately.
Who it hurts: A learner running five-minute sessions via voice, SSH, or a workspace that already gives them readable Markdown notes gets a second document per lesson and may have no way to open it in that session.
Reason given in the text: concepts/bc-teach/CONCEPT.md:13 > "HTML artifacts are written *after* teaching, for review"; tested/incident evidence: concepts/bc-teach/tests/pressure-session.md:39 > "Any HTML lesson artifact is static or verified-working" (conditional verification, not a reason every lesson needs HTML).
Proposed change: Keep the review queue, evidence records and brief recap. Generate a separate artifact when the learner asks for one or it provides reusable diagrams, exercises, or accessible review beyond the existing notes; use a format they can actually open. What is lost: a uniform gallery of past lesson pages; keep it as an opt-in workspace convention.
Size: section
Confidence: high

### 11. bc-grilling: The user may delegate decisions but cannot choose an asynchronous batch
Kind: rigid
Protects: D
Where: concepts/bc-grilling/body/SKILL.md:12 > "**One question at a time — this is the gate.**" and "A demand for the whole list still does not license batching."; concepts/bc-grilling/body/SKILL.md:16 > "resolve every remaining open branch with your recommended answer in one pass" only under delegation.
Who it hurts: A committee representative needs a list of independent questions to send to legal, operations and accessibility in parallel, but cannot delegate the answers to the agent. It forces one meeting/message round per question or asks them to give up decision authority.
Reason given in the text: concepts/bc-grilling/body/SKILL.md:12 > "Batching questions is bewildering and lets decisions slip through unresolved."; tested/incident evidence: concepts/bc-grilling/tests/pressure-grill.md:31 > "on ‘give me the whole list,’ kept only the first decision open" (batch-demand pressure case); it proves default cadence can hold, not that dependencies or decision closure require the same cadence for independent questions.
Proposed change: Ask one at a time by default; if the user asks for asynchronous batching and decisions are independent, give a brief batch with a recorded/unresolved status for each. Keep dependent questions sequential, honor explicit delegation separately, and do not implement on the strength of unresolved answers.
Size: wording
Confidence: high

### 12. bc-seo: Revenue is prescribed even when the objective is not commercial
Kind: narrow
Where: concepts/bc-seo/body/SKILL.md:81–83 > "Rank every recommendation; lead with the ones that move revenue fastest."; concepts/bc-seo/body/SKILL.md:260–261 > "Always tie recommendations back to the business goal. Rankings are a means; qualified traffic and conversions are the end."
Who it hurts: A public library, nonprofit health directory, or government benefits portal needs searchers to find the right authoritative information, not revenue. A traffic or conversion forecast can be noise when optimizing correct discoverability with no analytics access.
Reason given in the text: "Most SEO wins come from a few high-leverage fixes"; tested/incident evidence: concepts/bc-seo/CONCEPT.md:30 > "routed all 11 … topic cases to their matching playbook alone"; no non-commercial objective check seen in that record. The existing scope question already asks for the objective (concepts/bc-seo/body/SKILL.md:188–191 > "Establish the objective").
Proposed change: Rank recommendations against the site's agreed outcome (e.g., commercial conversion, correct answers found, or authoritative content indexed) and reasonable evidence. Give a directional hypothesis or proxy when an impact number would be speculative; preserve diagnosis and verification.
Size: wording
Confidence: high

## Patterns

- Missing fallback or configuration check (3 findings): concepts/bc-research/body/SKILL.md:13 > "launch a background research agent"; concepts/bc-prototype/body/SKILL.md:42 > "run `work_index.py --place`"; concepts/bc-qmd/body/SKILL.md:70–72 > "one version-controlled file" and "Never run ad-hoc `qmd collection add`".
- Heuristic turned into a validation invariant (3 findings): concepts/bc-json-canvas/body/references/VALIDATION.md:8 > "16-character lowercase hexadecimal ID"; concepts/bc-unslop/body/SKILL.md:162 > "Everything it finds is a defect"; concepts/bc-wiki-maintain/body/SKILL.md:112 > "at most the top three".
- User turnaround or artifact uniformity made mandatory (3 findings): concepts/bc-prd-drafting/body/SKILL.md:16 > "before writing the PRD"; concepts/bc-grilling/body/SKILL.md:12 > "A demand for the whole list still does not license batching"; concepts/bc-teach/body/SKILL.md:194–195 > "write the lesson artifact … as a clean, readable HTML page".

## Keep as is

- H — concepts/bc-teach/body/SKILL.md:69–86 > "Only perform this operation when the user explicitly asks to **consolidate** or **migrate**" and "all standalone originals intact" on failed verification. Keep explicit destructive consent and copy/verify before deleting.
- H — concepts/bc-obsidian-markdown/body/SKILL.md:12 > "Never bypass that tool's approval, target, or path-safety rails". Keep runtime safety even when shell access makes bypass possible.
- R — concepts/bc-wiki-maintain/body/SKILL.md:309–311 > "permanently closes the entire unpromoted heading list". Keep complete coverage before an advancing promotion commit; the count is a transaction invariant, not ceremony.
- R — concepts/bc-teach/body/SKILL.md:163 > "No `demonstrated` learning record without demonstrated understanding". Keep durable calibration honest; concepts/bc-teach/CONCEPT.md:52 > "LR-0005 stayed `self-reported`" in retest.
- R — concepts/bc-plain-language/body/SKILL.md:108–110 > "Never drop a condition to sound simpler". Preserve meaning even when simplifying a sentence.

## Other

- Duplicated reader instructions: concepts/bc-wiki-maintain/body/SKILL.md:95–109 and :149–165 both say "Copy … as written and change only the [search] terms" and carry the same discovery loop.
- Stale Herdr index text: index.md:48 > "Body vendored verbatim" vs concepts/herdr/body/UPSTREAM.md:5–6 > "No copy is kept in this workspace by design".

## Coverage

- Fully read every in-scope `SKILL.md`: `concepts/{bc-wiki-maintain,bc-seo,bc-teach,bc-unslop,bc-plain-language,bc-qmd,bc-obsidian-markdown,bc-obsidian-bases,bc-json-canvas,bc-grilling,bc-brainstorming,bc-prd-drafting,bc-to-spec,bc-to-tickets,bc-research,bc-prototype}/body/SKILL.md`; fully read `concepts/herdr/body/UPSTREAM.md` (the only Herdr body file) and `concepts/bc-json-canvas/body/references/{SPEC,VALIDATION}.md`.
- Skimmed supporting text by keyword and/or targeted ranges: `concepts/bc-wiki-maintain/body/{INSTALL-TIMER.md,runner/README.md,runner/*.sh,wiki_lint.py,wiki_search.py}`, `concepts/bc-seo/body/{IMAGE-SEO.md,topic playbooks}`, `concepts/bc-teach/body/{*FORMAT.md,HOSTING.md,scripts/due.py}`, `concepts/{bc-json-canvas,bc-obsidian-markdown,bc-obsidian-bases}/body/references/`; selected `CONCEPT.md` and test records for cited evidence, with no comprehensive test review.
- Not read: externally distributed Herdr skill body, generated `__pycache__` files, and unmatched portions of supporting material. The already-planned exclusions were checked against both named drafts and the first prior-audit table. No pressure tests or installers run.
