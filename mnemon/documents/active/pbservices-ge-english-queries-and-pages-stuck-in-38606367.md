---
id: "38606367-98ce-4780-a66b-f0b895cb1e97"
title: "pbservices.ge — English queries and pages stuck in Search Console position 2–20 (window 12 Aug – 7 Nov 2026)"
description: "Method and headline findings for the GSC \"English only, position 2–20\" band report on pbservices.ge: how English queries/pages were separated, the window and ranking convention, band totals, and the two actionable patterns (crypto-licence cluster with ~0 CTR, two competing cost-of-living pages)."
status: "active"
created_at: "2026-11-10T08:43:51.057Z"
updated_at: "2026-11-10T08:43:51.057Z"
content_hash: "b571ad919d61c2928d682661b56343e1c8342c5899e9b1c1bdb963d8d364a3df"
source_paths:
  []
session_ids:
  - "5208ee21-5204-4658-927a-3f5d4ddc933d"
memory_body_ids:
  []
---

# pbservices.ge — English queries and pages in the 2–20 band (GSC)

Live pull from Search Console property `https://pbservices.ge/` (siteOwner), 10 Nov 2026.
Window **12 Aug – 7 Nov 2026 (88 days)** — the last ~3 days are excluded because GSC finalises late, so
the tail is provisional. Source rows were pulled by the `search-console` MCP and exploded locally
(16,995 query rows → 7,008 English queries, 1,738 page rows → 215 English pages in band).

Durable artifact: `~/Documents/Reports/pbservices.ge/gsc-english-pos2-20-2026-08-12-to-2026-11-07.csv`
(100 rows, list/rank/keyword_or_page/clicks/impressions/ctr_pct/avg_position).

## Method worth reusing

- **Band filter:** `2 < avg_position <= 20`. Position 1.0–2.0 is excluded (already effectively won),
  >20 is a different project.
- **"English" definition:** ASCII-only text that is also not Turkish. This drops Russian, Georgian,
  Chinese, Arabic and Korean queries, and drops the non-English URL trees — `/ru/` (603), `/ar/` (138),
  `/zh/` (126). Note `/blog/` (468) and `/free-consultation/` (286) dominate the remaining
  non-ASCII *page* prefixes, i.e. those live under English URLs but carry non-ASCII query text — the
  query filter is what removes them, not the path filter.
- **Ranking convention:** sort by **impressions**, not clicks. In the 2–20 band clicks are near zero by
  definition, so impressions measure available visibility and the size of the prize.
- Two lists were requested and delivered: top queries (7,008 qualify) and top pages (215 qualify),
  each cut to top 20 in reply, top 50 in the CSV.

## Band totals

| Slice | Rows | Clicks | Impressions |
|---|---|---|---|
| Whole property (query rows) | — | 5,662 | 402,527 |
| English queries in band | 7,008 | 800 | 169,578 |
| English pages in band | 215 | 4,537 | 564,046 |

The page figure exceeds the property total because page rows are summed across every query the page
appears for; do not compare the two columns side by side as if they were one funnel.

## What the numbers say (two prioritised patterns)

1. **Crypto-licence cluster earns nothing.** Queries 7–12 (`crypto license in georgia`,
   `crypto license georgia`, `georgia crypto license`, `vasp license georgia`, `gecrypto`) plus
   `/services/crypto-license-georgia/` (14,497 impressions, pos 19.9) sit in the band but collect about
   12k impressions against ~23 clicks. Clearest title/meta CTR job on the site.
2. **Cost-of-living cannibalisation.** `/blog/cost-of-living-in-georgia-prices/` (75,987 impressions,
   816 clicks, pos 7.0) competes with `/blog/cost-of-living-georgia/` (9,807 impressions, pos 6.2) —
   the strongest English page is splitting its own intent.

Largest single opportunity by volume: `georgian passport` (7,710 impressions, 0 clicks, pos 10.0) and
the SEU/university cluster (`seu`, `seu portal`, `/info/university/georgian-national-university-seu/`),
which rank well but convert almost no clicks.

## Open offers

The parent turn offered two follow-ups that were not taken up: export to a Google Sheet, or a tighter
cut (clicks ≥ 1, or position 4–15) to strip the long tail.
