# Council brief: proven programming schools of thought for the owner's coding skills

Run folder: ~/.local/state/bc-swarm/2026-12-21-coding-schools-council/

Read first: `manifest.md` § Owner instructions in the run folder (the same text is copied into your task). It is the owner's own prompt, verbatim. Where this brief and the owner's words differ, the owner's words win.

## Background

The owner (Ben) is not a developer. He directs coding agents through a public set of skills (`~/Projects/agent-concepts/concepts/*/body/`). On 2026-12-20 a council like this one searched the web for design schools of thought; that run produced an opinionated opt-in stance (`bc-design-powerful-simplicity`) and improvements to the general skill (`bc-design`), drawn from 37signals' epicenter design, Xerox PARC's calm technology and Apple's deference. He now wants the same for programming and software architecture.

His filters, in his words (see the full prompt): "the best school of thoughts that have been proven to work over time"; "things that an llm might not necessarily follow on its own, because it would be a waste to create useless skills that actually just constricts the llm rather than liberating it"; "things that haven't been practiced just because they were time consuming for humans to do, but now since we have llms it can be done"; not experimental, "a proven track record"; "skills that lean towards intangibles and principles rather than 'strict recipes'"; taste for "simplicity, powerfulness and practicality"; he already likes "complexity behind simple seams".

## The question

1. **Schools.** Which schools of thought, bodies of practice or named principles in programming and software architecture have a long, documented track record (decades where possible, older than the design sources is welcome) and would change how a coding agent works? Go to primary sources and cite them (papers, books, the practitioners' own writing, documented outcomes in long-lived systems). Starting points only, not a list to confirm: information hiding and modular decomposition, the Unix philosophy, structured programming, conceptual integrity, abstract data types, design by contract, literate programming, formal inspections, fault-tolerance traditions, simplicity-versus-ease arguments, lean and extreme programming, lightweight formal methods, the testing practice of long-lived projects. Add schools not named here; say which famous ones lack evidence or have aged badly.
2. **The LLM filter.** For each candidate: does a capable coding agent already do this unprompted? Keep what an agent demonstrably or plausibly skips, gets wrong, or does only when told; drop what would only restate default behaviour or constrain it. Say what your judgment rests on (published evidence on agent coding behaviour, the failure records in this repository, or your own reasoning, labelled as such).
3. **Too expensive for humans, cheap for agents.** Which proven practices were rarely done only because of human labour cost (for example exhaustive inspection, proofs or models of small critical parts, property-based or mutation testing, writing the explanation before the code, building it twice), and are now affordable with agents? Keep the track-record bar: proven where it was practised, not experimental.
4. **Fit with what exists.** Read the owner's current coding skills and say per candidate: already covered (where), partly covered, missing, or in conflict. At least: `bc-codebase-design`, `bc-improve-codebase-architecture`, `bc-minimal-solution-ladder`, `bc-tdd`, `bc-code-review`, `bc-diagnosing-bugs`, `bc-naming-things`, `bc-domain-modeling`, `bc-performance-guardrails`, `bc-codebase-docs`, `bc-find-bugs`, `agent-kernel` (all under `~/Projects/agent-concepts/concepts/<name>/body/`, with `CONCEPT.md` beside each for provenance).
5. **The owner's taste.** Which schools match simplicity, power and practicality, and "complexity behind simple seams"? Where do proven schools disagree with each other in a way the owner must choose between (the equivalent of choosing powerful simplicity)? Name each such fork and its real costs.
6. **Form.** Should the result be spread across existing skills, become a new skill, become an opinionated opt-in stance called only sometimes or explicitly, or a mix? What should deliberately not be written down at all?

## Evidence

- `manifest.md` § Owner instructions and `evidence/owner-prompt.txt` — the owner's prompt, verbatim.
- The design run this copies: `~/Projects/agent-concepts/docs/research/2026-12-20-powerful-simplicity/` (README, council memo, owner answers, three school reports) and the two skills it produced, `~/Projects/agent-concepts/concepts/bc-design-powerful-simplicity/` and `~/Projects/agent-concepts/concepts/bc-design/`. Look at how sources were used and how principles were phrased.
- The current coding skills listed in question 4, and `~/Projects/agent-concepts/AGENTS.md` § Spirit (rules exist to liberate agents, with reasons).
- The web. Cite URLs; prefer primary sources.

## Questions for the owner

Besides your report, write up to 6 questions for the owner. The parent will merge and filter them, answer what evidence settles, and ask the owner the rest; in pass 2 every advisor sees all questions and answers.

The owner knows nothing about coding. Each question must therefore teach: explain the idea in plain words with an everyday analogy or a concrete example of what the agent would do differently, give 2 to 4 options, state what each option costs (time, money in agent usage, slower delivery, rigidity, what can go wrong), name your recommended option and why it fits his stated taste. Ask about values and trade-offs he can judge (how much slower for how much safer, one way or many, strict or forgiving), never about technical detail he cannot. Do not ask what the evidence already answers.

## Non-goals

No edits. Do not write final skill text; short example phrasings are welcome. No experimental or unproven practice presented as proven.
