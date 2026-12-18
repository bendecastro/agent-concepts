### WordPress-specific notes (apply when the site runs WordPress)
- **Indexing**: ensure *Settings → Reading → "Discourage search engines"* is
  **off** in production — it silently `noindex`es the whole site.
- **SEO plugin**: a single framework (Yoast / Rank Math / SEOPress) for titles,
  meta, sitemaps, schema, breadcrumbs — never two at once (conflicting tags).
  Configure templates per post type, not per-post manually.
- **Performance / CWV**: good host + page caching, object cache, CDN, image
  optimization (WebP/AVIF, lazy-load below the fold but **never** the LCP/hero
  image), minimal plugins. Plugin/theme bloat is the #1 cause of poor INP/LCP on
  WordPress.
- **Theme/templates**: clean semantic HTML, one `<h1>` per template, explicit
  image dimensions, valid heading order, fast TTFB (full-page cache + opcache +
  modern PHP).
- **Taxonomies**: `noindex` low-value tag/date archives to avoid index bloat and
  cannibalization; keep valuable category pages indexable and enriched.
- **Permalinks**: use "Post name"; avoid `?p=` and date-based URLs for evergreen
  content. Set 301 redirects when slugs change.
