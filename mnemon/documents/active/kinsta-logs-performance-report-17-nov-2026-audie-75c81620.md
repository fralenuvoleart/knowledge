---
id: "75c81620-5098-456c-881a-25aa7858a6db"
title: "kinsta-logs performance report — 17 Nov 2026 audience-value review (4 roles, gaps and fixes)"
description: "Review of the 17 Nov 2026 pbservices.ge performance report against its four audiences: quantified gaps (revenue, zero-leads, n=15 headline, beacon 404s, opaque \"other\") and prioritized fixes."
status: "active"
created_at: "2026-11-17T10:37:05.752Z"
updated_at: "2026-11-17T10:37:05.752Z"
content_hash: "ec0fc5252b7fa3944c512d8be1933307225a068401d3f4f5a6b1938043fa2b36"
source_paths:
  []
session_ids:
  - "1148f6a7-f363-4050-892c-189b5284661b"
memory_body_ids:
  []
---

# kinsta-logs performance report — 17 Nov 2026 audience-value review

Status: **review only (17 Nov 2026); nothing implemented.** Sample reviewed: `/home/francesco/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611170937_performance.pdf` (20 pages, Typst 0.15.1). Related: 14 Nov review `93c10d19-531f-4029-9f89-b3630fa1cd63`; beacon RUM schema `0c610373-6850-42b8-a197-f3d43f2bccfc`.

## Verdict per audience
- **Developer and webmaster: served well.** Every number traceable (evidence IDs E/K/CL/R), each insight card has "Next step" and "Done when", change column present, honest "not measurable / not verified" section.
- **Analyst: adequate.** Good segmentation (ad vs organic, mobile vs desktop, 2g/3g vs 4g/wifi, page type, country).
- **Business owner: served poorly.** No money attached to any finding.

## Gaps (quantified)
1. **No revenue link.** "Each ended ad-click page view is a paid click lost" (~44 ad clicks, 4.7% of 939) never gets ad-spend or lead-value attached — the owner sees a percentage, not a decision.
2. **Zero-leads buried, no action card.** 0 of 7 form-starters submitted in 44 hours is the most business-critical number but has no owner or "done when". Cause is scattered across findings #24 (WS Form config answers 401 to visitors), #30 (form sections hidden until animation runs — blank/empty form card), #31 (form falls back when scripts are late); the three were never synthesized into "the form funnel is broken".
3. **Headline speed rests on n=15.** "2.0 s LCP / 93.3% CWV pass" comes from 15 of 1,715 page views (<1%). 30.7% of beacons failed (1,835 of 5,978), 1,834 as 404 on `beacon-receiver.php` — a broken fralenuvole endpoint, not a traffic pattern; it belongs as a P1 action, not an appendix note. The same "2.0 s" also appears from CrUX (28-day) and RUM (15-sample) — three populations, one number.
4. **n=1 stats shown as headlines.** Desktop LCP "4.3 s (n=1)" and 2g/3g LCP "4.3 s (n=1)" are single measurements presented like real figures; suppress or mark "indicative".
5. **"other" bucket opaque.** 6,153 requests (43%), 38.6% uncached, slowest 5.92 s — a catch-all with no URL-pattern breakdown where the uncached cost lives.

## Prioritized fixes
1. Executive brief page (verdict + 3 numbers + 3 actions + owner/date) — business owner.
2. Attach ad spend and lead value → "revenue at risk" — business owner, analyst.
3. Form-funnel action card citing #24/#30/#31 — business owner.
4. Sample size next to every headline CWV; n<30 = "indicative" — analyst, developer.
5. Elevate beacon 404s (30.7%) to P1: fix the receiver endpoint first — developer.
6. Industry LCP/INP/abandonment baselines — analyst.
7. Break "other" by URL pattern — webmaster, developer.
8. 3–5 run sparkline for headline metrics — all four.

First fix: make the zero-leads finding impossible to miss.
