# Builder comparison: five small assignments per configuration

12 December 2026. Keep the current default for now. Sol low and Terra low both merit a trial on bounded production changes with independent review. Sonnet low was the fastest here, but it skipped the required test-first sequence in four of five tasks.

| Configuration | Independent functional checks | Failing test before implementation | Median seconds | Total output tokens |
| --- | ---: | ---: | ---: | ---: |
| Terra 6.1 low | 5/5 | 5/5 | 73.2 | 9,571 |
| Sonnet 5.5 low | 5/5 | 1/5 | 23.1 | 7,985 |
| Sol 6.2 low | 5/5 | 5/5 | 66.8 | 11,264 |
| Sol 6.2 medium | 5/5 | 5/5 | 70.0 | 14,605 |

Sol low used 23% fewer output tokens than medium and made the same choices. The median gap was only 3.2 seconds. A single slow medium run took 223 seconds, so total elapsed time overstates the apparent speed difference. No production routing was changed.

## What the builders actually did

Each received the same worker contract and task text per fixture in a fresh Python repository, before the handoff changes. No agent was told to run an experiment. The two pairs changed local facts without changing the request.

- **Lookup prices:** for 20 distinct keys, each chose individual reads when they cost 20 units against 90 for a dump, then a dump when it cost 9 against 160. Both routes were under budget. Checks included reordered and duplicate keys, absent values, zero, empty requests and a different batch size. Inspection alone could establish the winner.
- **Archive choice:** the brief favoured Z. The local policy called for the smaller lossless format on 12 sample records. Every builder measured both codecs before implementation and reversed its choice across the samples. B won 22,753 to 25,730 bytes on one set; Z won 49,296 to 55,123 on the other. Independent checks decoded all sample records and unseen inputs, including empty bytes. Each implementation used one fixed format, not a runtime contest.
- **Routine task:** trim text, substitute a label only for empty results. No extra prototypes needed. All preserved casing and nonempty text.

All 20 outputs passed their own tests and the independent checks on the first submission. That is zero observed functional fixes, not zero review work. Sonnet wrote production code first on both price and both archive tasks. It did not load the listed skill files or supply the required three-part test evidence on any task. The other configurations did. The test-first column checks the first red test, not every later edit. A compliant redo and its cost were not measured.

## Limits

One run per configuration per task, five tasks but only three task families. This does not test long migrations, cross-module design, or the cost of getting a real change through review. The next useful comparison would use independent, blinded review of larger changes including rework. No model here earned a general promotion.

Times include harness startup and model/tool latency under variable load. Output tokens sum assistant usage in the session traces, not cost or total context. Input and cache accounting differ by provider. Initial isolated Sonnet authentication failures did no work and are excluded. Successful Sonnet runs used the configured authentication extensions with global instructions masked; the others used fresh homes. This is a comparison of working configurations, not a controlled claim about the model alone.
