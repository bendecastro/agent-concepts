### Adult / age-restricted content (when relevant)
- **SafeSearch is the dominant visibility variable** for sites carrying adult
  content: filtered search hides flagged pages entirely, and ambiguous mixing
  can get borderline-SFW pages filtered too. Manage classification
  deliberately; don't let it happen to the site.
- **Separate explicit from non-explicit content structurally** — a distinct
  hostname or path prefix — so classification applies to the right section and
  the SFW section keeps full filtered-search visibility. Never interleave
  explicit and SFW assets in the same section, sitemap, or gallery.
- Google's documented mechanism for proactively flagging explicit pages is
  `<meta name="rating" content="adult">` — apply it on explicit pages only,
  never site-wide. Verify current SafeSearch documentation at runtime before
  large rollouts.
- Audit visibility in **both** SafeSearch modes (`site:` checks filtered and
  unfiltered) — a sudden filtered-mode disappearance of SFW pages is a
  misclassification incident to escalate.
- Age gates/interstitials: keep them lightweight and don't serve crawlers
  different content than users beyond the gate mechanism itself (cloaking
  risk); accept that hard-gated content may simply not be indexed and plan the
  public/preview layer accordingly.
