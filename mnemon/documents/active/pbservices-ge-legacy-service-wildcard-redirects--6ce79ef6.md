---
id: "6ce79ef6-0610-4cf0-af03-8b113038189f"
title: "pbservices.ge — legacy /service/ wildcard redirects and WordPress srcset size inflation (10 Nov 2026)"
description: "Verified per-language targets for the legacy /service/ 301s with the four-rule MyKinsta regex proposal, plus the media-library/srcset size explanation behind the 1800w image requests and the blog-only srcset filter option."
status: "active"
created_at: "2026-11-10T03:07:17.536Z"
updated_at: "2026-11-10T03:07:17.536Z"
content_hash: "20a73907000328661ab371855a6f7d8f571f8074e4a817df62703d18f0e03192"
source_paths:
  - ".agents/skills/kinsta-logs/references/site-context.md"
session_ids:
  - "afd87d45-974d-4c92-97c1-28db859988bd"
memory_body_ids:
  []
---

# pbservices.ge — legacy /service/ redirects without PHP, and where the extra image sizes come from

Two follow-ups from the 10 Nov 2026 kinsta-logs pass. Builds on
`82f1989d-fb9f-422a-8e17-de36df00df68` (canonical section paths, legacy `/xx/service/` are 301s) and
`069fadab-b231-4086-827b-b89a8b05c5d9` (probe user agent, Bot Protection). Those still stand; this
records the redirect mechanics and the image-size analysis.

## 1. Legacy `/service/` paths cost a WordPress render

**Problem:** `/service/...`, `/ru/service/...`, `/ar/service/...`, `/zh/service/...` still resolve through
PHP before the 301, so every hit pays a WordPress render. Replacing them with single MyKinsta rules would
mean ~66 entries.

**Verified targets** (live probes, 4/4 answered 301 on the first hop):

| Legacy | Target |
|---|---|
| `/service/<slug>/` | `/services/<slug>/` |
| `/ru/service/<slug>/` | `/ru/uslugi/<slug>/` |
| `/ar/service/<slug>/` | `/ar/offers/<slug>/` |
| `/zh/service/<slug>/` | `/zh/fuwu/<slug>/` |

Probed examples: `/service/free-zones-georgia/` → `/services/free-zones-georgia/`;
`/ru/service/nedvizhimostyu-renovatsiya/` → `/ru/uslugi/nedvizhimostyu-renovatsiya/`;
`/zh/service/wedding-tbilisi-georgia-zh` (no trailing slash) → `/zh/fuwu/wedding-tbilisi-georgia-zh/`;
`/ar/service/legal-services-georgia-ar/` → `/ar/offers/legal-services-georgia-ar/`.
The trailing slash resolves in one hop either way, so one rule per language covers both forms.

**Proposed fix:** four MyKinsta redirect rules with regex capture groups, which run at server level so
WordPress never wakes up:

```
^/service/(.+?)/?$      →  /services/$1/
^/ru/service/(.+?)/?$   →  /ru/uslugi/$1/
^/ar/service/(.+?)/?$   →  /ar/offers/$1/
^/zh/service/(.+?)/?$   →  /zh/fuwu/$1/
```

A single global rule cannot work: the target word differs per language. Order matters — MyKinsta
evaluates in sequence, so specific rules must come first and the wildcards after them; clear the cache
after adding. **Not yet applied, and the regex/ordering behaviour was taken from Kinsta's redirect-rules
documentation without a fetch recorded in this pass** — confirm on one URL before deleting the 66 rules.

## 2. WordPress adds the image sizes, not the editor and not EWWW

**Problem:** the post displays the `large` (768 px) size, yet `srcset` offers up to 1800w and a retina
screen with `sizes="817px"` picks the full file.

Media item 42810 read from the live REST API — every size that exists for that upload:

| Size name | Pixels | Origin |
|---|---|---|
| thumbnail | 240×240 | Media Settings, not the WP defaults |
| medium | 420×210 | Media Settings |
| medium_large | 768×384 | the size chosen in the editor |
| large | 1024×512 | Media Settings |
| `1536x1536` | 1536×768 | WordPress core size, added in WP 5.3 |
| full | 1800×900 | the original upload |

The editor's choice only decides which size is *displayed*. `srcset` always lists every generated size
and the browser picks by `sizes` × device pixel ratio (817 × 2 ≈ 1634 → the 1800w file). **EWWW Image
Optimizer is installed on this site** (staging/live `image_optimization_type: lossy` in Kinsta), but it
only converts and compresses those files — it does not decide the list, so no EWWW setting limits it.

**Limiting it to blog posts:** no plugin setting exists because the list is built in core. The clean
route is a small `wp_calculate_image_srcset` filter that drops candidates above ~1024w when
`is_singular('post')` — blog-only, everything else untouched. Removing the 1536 size globally is easier
but changes every page, so it is the worse first move.

**Keep the two costs apart:** extra sizes cost disk and bandwidth, not PHP. The PHP cost on those pages
comes from the separate defect where the whole `srcset` is copied into `src`, producing a burst of
~160 requests for URLs that cannot exist.

## Sources

- `.agents/skills/kinsta-logs/references/site-context.md` — probe UA must stay whitelisted in MyKinsta
  Bot Protection (the 403 Cloudflare block from 10 Nov was caused by a missing exception, and the note
  was added there this pass).
- Live redirect probes (4 URLs, then the `/zh` no-slash case) and the WP REST media read are the
  evidence behind the tables above; no repo file changed for either question.
