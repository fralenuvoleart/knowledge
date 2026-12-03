---
id: "a2b09746-025b-4ee1-b9cc-245483fab957"
title: "pbservices.ge — 28-day momentum baseline: page-language segment split, English vs Russian CTR/conversion divergence, and the Sheet write-access block"
description: "The 28d-vs-previous-28d pull that followed the three pbservices.ge band reports: per-page-language segment table (English/Russian/Armenian/Chinese) with impressions, clicks, CTR, position, sessions, conversions and deltas; why page language is not query language; the momentum-table rules; and the read-only share on the target Google Sheet that blocked writing."
status: "active"
created_at: "2026-11-10T09:18:31.643Z"
updated_at: "2026-11-10T09:18:31.643Z"
content_hash: "11cd8e0d3c089c571d1822df08bb7168d48df67dcf0c64064b86e26da584ef39"
source_paths:
  []
session_ids:
  - "d8cbaf58-399b-49e7-8083-6bb4f2487bc5"
memory_body_ids:
  []
---

# 28-day momentum baseline and the language segment split

Fourth follow-up to the pbservices.ge band reports. It inherits the data pull and conventions of:

- `38606367-98ce-4780-a66b-f0b895cb1e97` — GSC English position 2–20 pull, method, 88-day window
- `3cfa20f8-ffb9-4e92-b1a2-79b2380899a5` — GA4 conversions and CR definitions
- `a4699bd5-2dcf-46a1-8fb6-bd7d21b1345e` — ranking synthesis (position vs expected clicks, CTR curve)
- `9cc6397a-2341-4975-ba16-c3e2add8fca1` — mapping consistency, the English CTR anomaly, 7/28/90-day structure

Those four own the 88-day analysis. This record covers what only the **28-day windows** show, plus one
hard operational constraint discovered while trying to publish the tables.

## The split that matters: page language, not query language

The earlier CTR work segmented **queries** by script. This pull segments **pages** by URL tree
(`/ru/`, `/ar/`, `/zh/`, everything else = English). The two definitions disagree in principle — an
English URL can carry Russian query text and vice versa — so a page-language figure and a query-language
figure are not interchangeable and must never be set side by side in one table without saying which.

Window: 28 days vs the previous 28 days, cut at the GSC finalisation boundary (7 Nov 2026), Asia/Tbilisi.

| Segment | Impr 28d | Clicks 28d | CTR 28d | Pos 28d | Impr prev | Clicks prev | CTR prev | Pos prev | Sess 28d | Conv 28d | Conv prev | CR 28d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| English | 207,374 | 1,409 | 0.68% | 10.2 | 203,798 | 1,461 | 0.72% | 9.3 | 1,306 | 44 | 62 | 3.4% |
| Russian | 232,138 | 3,327 | 1.43% | 7.8 | 243,428 | 3,066 | 1.26% | 7.4 | 3,824 | 52 | 46 | 1.4% |
| Armenian | 4,576 | 74 | 1.62% | 8.0 | 4,911 | 83 | 1.69% | 7.6 | 70 | 6 | 14 | 8.6% |
| Chinese | 3,640 | 51 | 1.40% | 6.5 | 3,259 | 44 | 1.35% | 7.1 | 61 | 2 | 3 | 3.3% |

Headline: near-equal impression volume, but the Russian side pulls **2.4× the clicks and sits 2.4
positions higher** (7.8 vs 10.2). Meanwhile English organic conversions **fell 62 → 44** while Russian
rose 46 → 52, and English lost both position (9.3 → 10.2) and CTR (0.72% → 0.68%). Russian CR is the
lowest of the four (1.4%) — it is a traffic engine, not a conversion one; English is the conversion
engine on a third of the clicks.

This is the segment split that revises the earlier "1,236 clicks missing" estimate for
`/blog/cost-of-living-in-georgia-prices/`: applying one blended CTR curve across a multilingual
population overstated the gap. Direction holds; size needs the split first.

## Working set and table rules (decided with the owner, 10 Nov 2026)

- 116 English pages in the 2–20 band; the **top 50 carry 86% of impressions**; the full set stays in CSV.
- `dPos = previous − current`, so **positive means the page moved up**. This sign convention is the one
  thing every reader gets wrong; state it in the tab header.
- 28d vs previous 28d is the workhorse window; 90d vs previous 90d is the baseline; 7d only for the top
  10 pages, because 4,537 clicks over 88 days is ~2.8 clicks per page per week and Poisson noise on 3
  clicks is ±60%.
- Measure momentum in **position**, not clicks, below ~20 clicks/week. Always show impressions beside
  clicks so a click drop caused by lost visibility stays distinguishable from one caused by lost CTR.
- End any short window at the data cut-off, never "today" — GSC's last ~3 days are unfinalised and would
  show a partial week against a full one.

## Operational block: the target Sheet is read-only for the service account

Destination chosen by the owner: Google Sheet `1I0o7SnTMglJzZn3J7vHHjn5NsxHUB7REtaON9taoO6g` (empty,
so no overwrite risk). The MCP `connectors` service account
`pbs-service-account@pb-services-1729760938249.iam.gserviceaccount.com` **can read but not write** it —
`values.append` returns `403 The caller does not have permission`. Diagnosis is the share, not the
credentials: token acquisition succeeds, and probe writes to test ranges also fail.

So before any future "write the tables into the Sheet" request: check the share first and ask for
**Editor** on that file rather than retrying the write. Fallback offered and not yet taken: a local
`.xlsx` in `~/Documents/Reports/pbservices.ge/`. Nothing in the owner's sheet was modified.

## Still unverified

The leading explanation for English CTR at ~position 6 (11,843 impressions, 45 clicks on the
cost-of-living page) remains that English informational SERPs answer the query above the organic
results. GSC cannot show this; it needs a live SERP check on two or three queries. Do not present it as
established.
