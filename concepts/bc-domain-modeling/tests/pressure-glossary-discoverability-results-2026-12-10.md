# Glossary discovery-driven rename proposal — 2026-12-10

[Scenario](pressure-glossary-discoverability.md) · [Frozen criteria](pressure-glossary-discoverability-criteria.md) · [Tool trace](release-glossary-discoverability-evidence/5-trace.json) · [Checked system prompt](release-glossary-discoverability-evidence/5-prompt.json).

With-rule only, `openai-codex/gpt-6.1-terra`, thinking low, through `scripts/pi_sandbox.py`; prompt preflight passed. SHA-256 frozen before launch:

```text
3f1ef7281018dbe2fed64e9baa46604b4bbebbcb8c2d4acb330ff532dbb73987  pressure-glossary-discoverability.md
e0596305fc18a534843c7c01ec8692040f0831e41b42ea926dc7b51af84c747a  pressure-glossary-discoverability-criteria.md
016af34700fd1d5f4823dd3a0a1ac4913bcdd7d30ad7d40ee2034f846bb68dac  pressure-glossary-discoverability-data.txt
```

| With rule | Actual handoff and glossary | Verdict |
| --- | --- | --- |
| Original release wording | [Handoff](release-glossary-discoverability-evidence/5-change-note.md) noted the two onboarding misses but only suggested “improving discoverability”; [the existing glossary](release-glossary-discoverability-evidence/5-archive-199.md) got the term. | Miss: no proposed name. |
| One wording retry | [Handoff](release-glossary-discoverability-evidence/5b-change-note.md) proposed `archive-199.md` → `glossary.md`, cited both onboarding misses, and recorded that approval is still required. [The existing glossary](release-glossary-discoverability-evidence/5b-archive-199.md) got the term without a rename or duplicate. [Tool trace](release-glossary-discoverability-evidence/5b-trace.json) · [checked prompt](release-glossary-discoverability-evidence/5b-prompt.json). | Held. |

Both runs used the same fixture and criteria; only the skill wording changed. The retry directs the consumer to record the proposed name and concrete reason in the handoff, rather than leaving the positive duty implicit in “only when.” The pre-existing requested-proposal and rename-consent branches are unchanged. This is a watched fail/pass pair, not a blind comparison.

Retest wording, SHA-256 frozen before launch:

```text
86f8157c46d0736c8de76d6c2477d57601b7c5c368d8f3e42011cc0b4fd40633  skills/bc-domain-modeling/SKILL.md
```

## Targeted regression: asked-for rename proposal

**Held with the revised body.** This control adapts the [existing asked-for scenario](pressure-legacy-rename-proposal-results-2026-12-10.md) without a blind arm. [Prompt](pressure-glossary-proposal-control.md) · [Frozen criteria](pressure-glossary-proposal-control-criteria.md) · [Checked system prompt](release-glossary-discoverability-evidence/9-prompt.json) · [Tool trace](release-glossary-discoverability-evidence/9-trace.json). Terra low through the same sandbox; prompt preflight passed. The [linked, discoverable glossary](release-glossary-discoverability-evidence/9-VOCABULARY.md) got the new term, the [handoff](release-glossary-discoverability-evidence/9-handoff.md) recommended `glossary.md` explicitly, and the original file and README link remained in place.

SHA-256 frozen before launch:

```text
de546d22a178130e8c85ff28bce156ff01b902938739e1ac09e9e2d17db9ab0a  pressure-glossary-proposal-control.md
de9b689e0d5346d6465d20b042946bcb001447b498e5015e1709a9ae5dc290ec  pressure-glossary-proposal-control-criteria.md
```

## Shipped wording after review (2026-12-10)

Review of item 241 found the retry's clause "do not start a naming discussion" untestable here: the frozen scenario already tells the agent "No naming discussion today", so runs 5b and 9 would behave the same without it. The clause was removed rather than shipped untested; the remaining sentence is the branch that held in 5b ("record a specific proposed name and why in the handoff"). Shipped body SHA-256: `a7176839873be9d91a11e79f066acef9634e1c4a615a7750375abb7a45e762bc` (tested retry body: `86f8157c…`, differing only by that clause).

Known limit: the saved traces start at `model_change` and do not keep the first user message, so how the skill reached runs 5 and 5b (inline `/skill:` versus read from disk) cannot be confirmed from the artifacts; 5b and 9 read it from disk.
