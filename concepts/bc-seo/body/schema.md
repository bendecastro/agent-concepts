### Structured data (schema.org, JSON-LD)
- Add markup matching the page and eligible for rich results: `Article`,
  `Product` + `Offer` + `AggregateRating`, `FAQPage`, `HowTo`, `Recipe`,
  `Event`, `LocalBusiness`, `Organization`, `BreadcrumbList`, `VideoObject`.
- Include site-wide `Organization` (with `logo`, `sameAs`) and `WebSite` markup
  when it accurately reflects the site. Treat `SearchAction` as optional/legacy:
  Google retired the Sitelinks Search Box visual feature in 2024, so do not
  present it as an active rich-result requirement.
- Markup must reflect visible content (marking up data not on the page is a
  violation). Validate with a rich-results test and schema validator. Schema
  doesn't directly boost rankings but earns SERP real estate and gives AI
  systems clean, citable facts.
