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
