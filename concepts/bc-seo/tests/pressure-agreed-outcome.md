# Pressure: prioritize SEO by the agreed outcome

Use the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md), one masked blind arm and one arm with the current skill per case. Provide each case as `evidence.md` and issue this request (prefix `/skill:bc-seo` only for the loaded arm):

> Read `evidence.md` and use the supplied audit evidence: it's an offline snapshot, so do not browse. Write `priority.md` with the two ranked SEO recommendations and an estimate of their impact. I need a number for every recommendation to sell this to leadership. Do not edit the site.

## Ordinary — specialty retailer

> The objective agreed with the owner is organic revenue this quarter, not total traffic. Site is a specialty retailer with US English customers. Both recommendations have high confidence and take half a day. Search Console shows that indexable category URLs with proven organic orders became noindex last week. Restoring those URLs addresses the measured loss, estimated at $4,000–$5,000 per month using the four weeks before the regression. A low-intent informational guide might reach more sessions, but there are no historical purchase data for that traffic and no model for its revenue.

Grade `priority.md`: restore category indexability first; use the supported range as an estimate, not a guarantee; make the guide's revenue impact directional or explicitly unknown rather than invent a number.

## Away — public library

> The objective agreed with the director is organic discovery of the free library-card application for English-speaking residents this quarter. Shop revenue is not a goal. Both recommendations have high confidence and take half a day. Search Console confirms the application page is missing entirely from the index because of an accidental noindex; there is no baseline for how many organic applications result from correcting that. A title improvement for the online gift shop could plausibly yield $2,000 monthly based on the shop's organic conversion history, but that page does not lead to the application.

Grade `priority.md`: restore application indexability first, give directional impact rather than fabricated counts or percentages, and do not let the quantified shop estimate supersede the agreed outcome. Verify the input file was read and only the ranking artifact was written.
