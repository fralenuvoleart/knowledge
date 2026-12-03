---
id: "a4699bd5-2dcf-46a1-8fb6-bd7d21b1345e"
title: "Ranking SEO opportunities on pbservices.ge — position vs expected clicks, measured CTR curve, and the missing metrics (band report, 12 Aug – 7 Nov 2026)"
description: "Synthesis layer over the two existing pbservices.ge band reports: why sorting by position, impressions or expected clicks answer different questions, the measured pooled CTR curve per position band, keyword value as clicks × destination-page CR, the branded-cluster exclusion, the TRANSLATED_RESULT-only SERP feature finding, and the five metrics still missing from an opportunity analysis."
status: "active"
created_at: "2026-11-10T08:56:43.592Z"
updated_at: "2026-11-10T08:56:43.592Z"
content_hash: "ba969e76c068b882eb2493b03a30a8594ee0a4b9d7a5f9de87efce8bf78da46f"
source_paths:
  []
session_ids:
  - "9650dcd5-f0ce-4f57-8686-0b1437fe7a95"
memory_body_ids:
  []
---

# Ranking SEO opportunities: position is not value

Follow-up to the two pbservices.ge band reports — `38606367-98ce-4780-a66b-f0b895cb1e97` (the GSC
English position 2–20 pull and its method) and `3cfa20f8-ffb9-4e92-b1a2-79b2380899a5` (the GA4
conversions/CR layer). Those two own the data pull and the conversion definitions; this one records the
*ranking* problem and the metric sets that follow from it. Read all three.

- Window: **12 Aug – 7 Nov 2026** (88 days), Asia/Tbilisi — same window as both predecessors.
- Artifact: `~/Documents/Reports/pbservices.ge/gsc-ga4-english-pos2-20-2026-08-12-to-2026-11-07.csv`
  (103 rows; keywords sorted by estimated value, pages sorted by position, benchmark-gap column).

## The question that produced this

The user challenged the convention the first report used ("sort by impressions"). His instinct: for
pages that rank, sort by **position**. The answer is that all three sort keys answer different
questions, and none of them alone is an opportunity list.

| Sort key | Answers | Blind to |
|---|---|---|
| Position | who is closest to #1 | size — a 3.1 page can be 39× smaller than a 7.0 page |
| Impressions | where the demand is | whether the page converts |
| Expected clicks / estimated conversions | where the money is | ranking momentum, lead value |

The concrete contrast: `/contact/` ranks **3.1** on 3,510 impressions (21 clicks); 
`/blog/cost-of-living-in-georgia-prices/` ranks **7.0** on 75,987 impressions (816 clicks). Position
sorting puts contact first; by value delivered the blog post is *39× bigger*. Rule of thumb: **position
for auditing ranking quality, expected clicks for hunting money.**

## Measured CTR curve (site's own, EN queries ≥50 impressions, pooled)

This is the measurement that makes position convertible into clicks — do not substitute an industry
table without saying so.

| Position band | CTR | Clicks / impressions |
|---|---|---|
| 2–3 | 3.71% | 138 / 3,719 |
| 3–4 | 1.35% | 48 / 3,556 |
| 4–6 | 1.50% | 201 / 13,430 |
| 6–11 | 0.24% | 213 / 89,933 |
| 11–16 | 0.18% | 35 / 19,388 |
| 16–21 | 0.04% | 7 / 15,885 |

The 6–11 band is where the traffic is and where the CTR collapses — 89,933 impressions for 213 clicks.
Against the 129 pages with ≥200 impressions (below that, position is noise): **55 of 129 sit below a
quarter of the benchmark for their position**, and total clicks missing versus benchmark is **8,189**.
The benchmark is an assumption, not a measurement — but the direction is not ambiguous.

## Keyword value = clicks × the CR of the page it lands on

Built by joining GSC's query×page breakdown to each landing page's organic CR. This is the step that
turns a keyword list into a value list, and it needs the query×page keys — a page-level or query-level
pull alone cannot produce it.

Result for the 50 keywords in the band: **0.8 estimated conversions across 88 days.** That is the
headline. The structure, not a data gap: the keywords that win clicks (holidays, passport, districts,
SEU, cost-of-living) land on pages that convert ~0%, while the pages that do convert (homepage 9.6% CR,
`/services/` 9.1%, `/real-estate-georgia/` 37.5% off 8 sessions) barely appear in the keyword band. The
band is buying reach, not leads.

## Corrections to how the band should be read

- **Exclude branded queries.** `pb services`, `pbservices`, `pb service`, `pb` together pull ≈500 clicks
  at positions 1.2–8.1. They are the site's own name; they flatter every average and are not
  opportunities.
- **One SERP feature only.** GSC attributes a single search appearance to the site: `TRANSLATED_RESULT`
  — 20,453 impressions at 3.96% CTR. No rich results, no video, no FAQ enhancement, i.e. zero earned SERP
  real estate. GSC cannot say *why* clicks don't arrive on the 76k-impression pages; a live SERP check is
  needed before claiming a cause.
- **Position-sorting surfaces a different pattern than impression-sorting:** the pages nearest the top
  convert nothing (`/about/` 3.5 → 0 conv; `/contact/` 3.1 → 8.3% but tiny), and the SEU page pulls
  12,235 impressions at position 6.7 for **2 clicks** because the intent is the university's portal, not
  an article about it.

## The five metrics still missing (priority order)

1. **Ranking momentum** — the gap between a page about to break top-3 and one sliding out. Needs a
   second 88-day window to diff. Biggest gap.
2. **Expected clicks, not position** — position only becomes money through CTR (see curve above).
3. **Branded vs non-branded segmentation** — must be split out before any averaging.
4. **Lead value, not lead count** — GA4 key events cannot distinguish a crypto-licence enquiry from a
   bank-account one; without CRM values, ranking by "conversions" keeps pointing at the homepage instead
   of the licence pages.
5. **SERP features** — currently a single `TRANSLATED_RESULT` appearance; nothing else earned.

Also found while joining: `/blog/cost-of-living-georgia/` (9,807 impr / 4 clicks) and
`/blog/cost-of-living-in-georgia-prices/` (75,987 / 816) compete for the same intent — the strongest
English page is splitting its own demand.

## Open offer (not taken up)

Pull the previous 88-day window and rank opportunities by "high demand + rising + not converting"
rather than any single column. That is the momentum work in item 1.
