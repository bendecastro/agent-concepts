# Rigidity and narrowness audit of the skills repository (2026-12-10)

Owner decisions (2026-12-10): all ten groups become work items (219 to 228); HTML and other formats stay as defaults, not requirements; public skills carry defaults and the owner's stricter choices live in private preferences or overlays; rules against irreversible harm and rules agents talk themselves out of stay hard; hard wording elsewhere only where a weak-model test shows the nudge fails.

Seven read-only scouts read all 64 concept bodies, the README and five guides, at commit e2cdb1ff. They returned 74 findings, each with a quoted line. I checked 24 quotes against the files: all present. Nothing here repeats the two planned items (time sinks; narrow rules and the planning guard). Full findings with quotes: [evidence/](evidence/) (one file per scout track, plus the brief they worked from).

Findings are grouped into ten candidate work items, strongest first. "Keep" marks scout findings I would not act on.

## A. The instruction-writing skill teaches rigid wording (root cause)
`bc-prompting-agents` is the library every other skill is told to copy from. Its reusable blocks say "before any tool call, decide ALL files", "After any write/update, briefly restate", "never make single-step plans", "never end a turn with only a plan", with no reason and no way out. Its own opening asks for guidance "flexible enough that the agent applies its own reasoning".
Change: rewrite the blocks as default + reason + when to deviate, and add that shape as the house pattern. Size: small. Fixes the source of new rigid rules.

## B. The kernel (loaded in every session of every user)
1. "Workers and reviewers never run the full suite or full gate, even when a project page says to". In a ten-test library the full suite is the cheapest check; and the rule overrides the stranger's own project page. Change: avoid duplicating expensive full runs; follow the project's assignment.
2. Storage safety names pytest `--basetemp`, `mktemp -d`, `/tmp/` and a before/after footprint scan for every test run. Change: keep "bounded, cleaned scratch"; move the pytest and Unix specifics out of always-on text.
3. "proactively ask whether to push" after every commit, also on local-only tasks. Change: ask when publishing is part of what was asked; else say the work stayed local. The consent rule itself stays hard.
4. Keep: "make the case before any edit, then stop". Pressure-tested 0/3 to 3/3 and it is a rule agents talk themselves out of. One small addition is fair: independent, undisputed work may continue.

## C. What a stranger reads first (README and guides)
1. No light path: the README goes straight to scaffold, plan, pipeline. Someone with one note or a small docs site is never told a single skill and a normal session are enough.
2. Overclaims that make the skills sound stricter than they are: "Every change starts with a failing test", fresh-agent review "for every change", guardrails "run on every change" (the skill itself runs slow checks before a release).
3. Install packs read as minimum requirements.
4. Setup is described as producing a failing gate and CI for every project type, though learning and knowledge projects get neither.
5. The pipeline lands on trunk and cannot open pull requests; this is listed as a design choice, not as a limit a protected-branch team must know before starting.
6. `bootstrap.md` and `harnesses.md` give manual users contributor duties ("update `harnesses.md`", "record every real deploy").

## D. This repository's layout treated as required (largest group)
- `bc-pipeline-to-done`: only the scaffolded `work/` table or GitHub issues count as a queue; anything else is reported "empty". The planner's own fallback `tasks.md` cannot be drained. Issue source uses one project's labels; target discovery assumes `origin`; a missing Python dependency blocks a local run.
- `bc-performance-guardrails` and `bc-design`: a first limit requires copying the scaffold's page into `docs/guardrails/README.md` "in its own commit" and using `scripts/gate`.
- `bc-security-audit`: artifacts only inside a Git checkout. `bc-find-bugs`: needs a Git worktree and branch. `bc-triage`: rejection must be a file in `.bc-agent/out-of-scope/`.
- `bc-prototype`, `bc-file-findings`, `bc-work-sync`, `bc-improve-codebase-architecture`: assume the scaffold's work index.
- `bc-research`: "launch a background research agent" where the harness has none. `bc-usability-testing`: replay needs a second model vendor. `bc-qmd`: one local collection needs a versioned rollout file.
- `bc-durable-subagents` recovery: the generic ladder needs Pi's handoff fields. `bc-handoff`: store keyed by folder basename, so two projects named `app` collide.
Change, one pattern for all: use the project's existing home or tool first; offer the scaffold's as the default when none exists; without it, degrade in one line instead of stopping.

## E. Counts and thresholds stated as rules
"about 25 tests or 60 s" per file as a review finding (`bc-tdd`, `bc-code-review`); simplification pass "unless fewer than 10 changed lines"; "3-5 ranked hypotheses"; reviewer "at most two commands"; wiki "at most the top three"; council relay "at most five"; "strongest model you can run"; "Any prefactoring is its own first slice"; two parallel reviewers for every review; `max-parallel=1` whenever there is one driver; fixed critique rounds in `bc-design`; canvas IDs must be 16 hex characters though the format allows any; `bc-unslop` "Everything it finds is a defect" for typography.
Change: state what the number protects, keep the number as an example, let the agent size it. The time-sinks item already adds a review check for unexplained hard counts; this group is the backlog that check would find.

## F. Verification ceremony not sized to the project
- `bc-writing-plans` / `bc-executing-plans`: every plan has "one shared baseline and one landing run of the full suite", and a commit per task, also where there is no suite or no Git.
- Drain: a three-level test trailer is required even when test-first does not apply; targeted checks are chosen by test file name.
- `bc-tdd`: property tests "Required"; if the library cannot be added, "stop and escalate". An exhaustive table or the runner's own generator would give the same evidence.
- `bc-diagnosing-bugs`: "No command, no hypothesis phase" also blocks read-only probing. `bc-audit-tests-and-ci`: write a hypothesis before even looking at the project.
Keep hard: watch the test fail first; verify before claiming done; never report an unrun check.

## G. Required documents
Standalone dark-theme HTML reports in four audit skills regardless of size; an HTML recap after every lesson in `bc-teach`; a second spec file in the planner's fallback; a glossary entry for every new public name; a separate test-seam sign-off before a PRD draft; a rename proposal on every `bc-domain-modeling` run for users of `CONTEXT.md`.
Change: produce the document when the reader or the size calls for it; a short note otherwise.

## H. `bc-durable-subagents`: right core, too wide
- "integrate before any other dispatch": blocks sending a reviewer before applying the change it should review. Change: secure the result at once; landing can wait.
- Closing inventory lists every worktree in the repository, including other people's. Change: this run's only.
- "Workers never run the full suite" repeats the kernel rule (see B1).
- Keep: "two or more children means async". Backed by a recorded total loss, and the text already lets other harnesses use an equivalent.

## I. Scaffolded project rules (`bc-setup-project`)
GitHub Actions workflow always written, also for GitLab or no CI; fixed run-time budgets that block feature work after two slow runs; an item cannot be dropped unless it passes; every closed item estimates agent spend from local transcripts; item numbering assumes one checkout; starter items chosen by "has source code"; a declined timer leaves a permanent TODO.

## J. Plain bugs found on the way
- `bc-wiki-maintain` search tokenizer is ASCII-only (`[A-Za-z0-9]+`): Cyrillic or Japanese queries return nothing. Confirmed by running the pattern.
- `bc-seo`: "lead with the ones that move revenue fastest" for non-commercial sites.
- `bc-self-improve`: an unanswered report about one project blocks a review of another.
- Stale lines: `index.md` on herdr; `bc-plan-to-pipeline` steps 22 and 82 contradict each other.

## Not recommended
- `bc-grilling` one question at a time: tested, and it is the skill's purpose. At most: allow a batch when the user must forward independent questions to other people.
- Anything that weakens: consent before publishing, recover before relaunch, typed confirmation before discard, watched failing test, "advisor agreement never confirms a bug".

## Cost note
Under the agreed policy, each softened rule that enforces discipline needs a weak-model pressure test (blind and with the rule). Groups A, C, J and most of D are wording or fallbacks with reading checks or light tests; B, E, F and H touch tested discipline rules and cost real test runs.
