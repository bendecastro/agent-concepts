### Technical SEO
- **Indexability**: verify robots.txt isn't blocking important paths; check for
  stray `noindex`/`nofollow`; confirm canonicals are correct; ensure key pages
  return `200`. Audit "Crawled – currently not indexed" / "Discovered – not
  indexed" (usually a quality or internal-linking signal, not a bug to ignore).
- **Architecture**: important pages reachable within ~3 clicks of the home page;
  clean hierarchy; a valid XML sitemap submitted; HTML breadcrumbs.
- **Image-first sites** (galleries, photography, visual catalogs): the organic
  surface is dominated by Google Images / visual search, Discover, and
  taxonomy/gallery pages rather than article rankings. Verify: image entries in
  the XML sitemap (`<image:image>` extensions or a dedicated image sitemap),
  `max-image-preview:large` in the robots meta (a precondition for large image
  previews and most Discover treatment), indexable category/gallery pages with
  real introductory text, and per-asset metadata quality at scale — delegate the
  per-asset work to `IMAGE-SEO.md`.
- **Core Web Vitals** (optimize field data, p75):
  - *LCP*: optimize the largest above-the-fold element — server response (TTFB),
    render-blocking CSS/JS, image sizing/format, `fetchpriority="high"` and
    preload for the hero, CDN/caching.
  - *INP*: reduce main-thread work — break up long JS tasks, defer/remove unused
    third-party scripts, avoid heavy event handlers; frequently the binding CWV
    metric and often the biggest win — confirm which metric is failing in field
    data before optimizing.
  - *CLS*: set explicit dimensions on images/iframes/ads, reserve space for
    dynamic content, avoid injecting content above existing content, preload
    fonts.
  - Measure with field data (CrUX-based tools, Search Console's CWV report,
    `web-vitals` in production). Lab tools (Lighthouse) are for debugging, not
    for judging pass/fail.
- **Mobile**: responsive, adequate tap targets, no intrusive interstitials,
  content parity with desktop (mobile-first indexing).
- **HTTPS**, no mixed content, sane redirects (no chains/loops, 301 for
  permanent moves), custom 404s, fast TTFB.
- **JS rendering**: if the site is JS-heavy (SPA), confirm the crawler can render
  the content — prefer SSR/SSG or dynamic rendering for critical content; verify
  with a rendered-HTML inspection.
