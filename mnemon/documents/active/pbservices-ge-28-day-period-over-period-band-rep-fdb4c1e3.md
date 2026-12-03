---
id: "fdb4c1e3-cc54-419d-804d-e1ba25894230"
title: "pbservices.ge — 28-day period-over-period band report: English conversion drop, language segments, and the GA4 homepage path bug"
description: "28d vs prior 28d pbservices.ge band report: English conversions 134→82 driven by homepage and the bank-account service page, language segment split, keyword value block, and the GSC `/` vs GA4 empty-path homepage join bug that caused the first-pass error."
status: "active"
created_at: "2026-11-10T09:24:19.871Z"
updated_at: "2026-11-10T09:24:19.871Z"
content_hash: "3f9a2b7e47bf884e679aab389d4ac22060191908e6be1e12d04ca3cb99a403ce"
source_paths:
  - "Documents/Reports/pbservices.ge/gsc-ga4-english-pos2-20-2026-08-12-to-2026-11-07.csv"
session_ids:
  - "dc46c1fa-e1c7-489d-a9d2-c2a90a187407"
memory_body_ids:
  []
---

# pbservices.ge — 28d vs prior 28d band report (11 Oct – 7 Nov 2026)

Fourth follow-up in the pbservices.ge band-report series. The three predecessors own the 88-day
(12 Aug – 7 Nov 2026) pull and its definitions — read them before reusing any number here:

- `38606367-98ce-4780-a66b-f0b895cb1e97` — GSC English position 2–20 pull and method
- `3cfa20f8-ffb9-4e92-b1a2-79b2380899a5` — GA4 conversions/CR layer, key-event definitions
- `a4699bd5-2dcf-46a1-8fb6-bd7d21b1345e` — ranking synthesis (position vs expected clicks, CTR curve)
- `9cc6397a-2341-4975-ba16-c3e2add8fca1` — keyword↔page mapping, CTR anomaly, 7/28/90-day structure

This record adds what those do not have: a **period-over-period 28-day window**, a **page-language
segment split**, and a **correction** to the GA4 attribution of the homepage.

## Windows and artifact

- Current: **28d, 11 Oct – 7 Nov 2026**. Previous: **28d, 13 Sep – 10 Oct 2026**. Time zone
  Asia/Tbilisi. GSC finalises ~3 days late, GA4 ~2 — the tail is provisional.
- Keyword block uses the longer **88d, 12 Aug – 7 Nov 2026** window on purpose: 28d is too thin for
  position 2–20 queries.
- Sheet: `https://docs.google.com/spreadsheets/d/1I0o7SnTMglJzZn3J7vHHjn5NsxHUB7REtaON9taoO6g`
  — everything in **Sheet1**, four blocks: `A1:A17` read-me (windows, definitions, caveats),
  `A20:S73` English pages 28d vs prior (50 rows, 19 columns), `A76:M82` segment split by page
  language, `A85:H116` keywords 2–20 with estimated conversions.
- CSV, full 116-page set: `~/Documents/Reports/pbservices.ge/gsc-ga4-english-pos2-20-2026-08-12-to-2026-11-07.csv`
  (the reply described it as 116 rows; the 88d document records 103 for the same path — reconcile
  before citing a row count as fact).

## Connector constraint that shaped the deliverable

The `connectors` Sheets write tool **cannot create a tab**; it only writes to tabs that already
exist. That is why the four blocks are stacked in one tab with blank-row separators instead of being
split into `Read me` / `Pages` / `Segments` / `Keywords`. Splitting requires the owner to add the
tabs first.

## The correction: GSC `/` vs GA4 empty path

First pass reported English at 44 conversions vs 62 prior (CR ~3.4%). That was **wrong**. The GA4
page-path lookup was normalised in a way that dropped the homepage, because **GSC reports the
homepage as `/` while GA4 reports it as an empty path**. The homepage's 400 organic sessions and 38
conversions were being discarded from the join.

Corrected English figures: **82 conversions vs 134 prior, CR 4.8%**. Any future GSC↔GA4 join on this
property must normalise the homepage path on both sides or it silently loses ~1/3 of English
conversions.

## Segment split by page language (URL tree), 28d vs prior 28d

| Segment | Impr 28d | Clicks | CTR | Pos | Impr prev | Clicks prev | Org sess | Conv 28d | Conv prev | CR |
|---|---|---|---|---|---|---|---|---|---|---|
| English | 207,374 | 1,409 | 0.68% | 10.2 | 203,798 | 1,461 | 1,706 | 82 | 134 | 4.8% |
| Russian | 232,138 | 3,327 | 1.43% | 7.8 | 243,428 | 3,066 | 3,824 | 52 | 46 | 1.4% |
| Armenian | 4,576 | 74 | 1.62% | 8.0 | 4,911 | 83 | 70 | 6 | 14 | 8.6% |
| Chinese | 3,640 | 51 | 1.40% | 6.5 | 3,259 | 44 | 61 | 2 | 3 | 3.3% |

Russian carries more impressions and clicks than English but converts at roughly a third of the rate.
English is the only segment losing clicks and conversions.

## Where the 52 lost English conversions sit

Not spread out — **two pages**:

- Homepage `/`: **72 → 38 conversions**, organic sessions 445 → 400, clicks 327 → 300,
  position 5.9 → 5.7. CR 12.1% → 7.8%.
- `/services/bank-account-georgia/`: **28 → 18 conversions** on **191 → 111** organic sessions,
  while **clicks rose 18 → 33** and impressions 915 → 1,254 (CTR 1.97% → 2.63%, pos 7.2 → 6.8).

Everything else nets out. The service page is the site's most efficient page at **14.4% CR**, so the
conversion loss is a traffic/attribution question, not a page-quality one. **Clicks up while organic
sessions fall by 42% does not reconcile** — check for a URL change or partial loss of GA4 attribution
before treating it as a trend.

## Page movers in the 28d English block

- Riser: `/blog/georgias-ten-best-banks/` — impressions 4,375 → 8,627 (+4,252), position 6.7 → 5.2,
  clicks 42 → 67, sessions 65 → 83.
- Faller: `/blog/weather-in-georgia/` — impressions 7,455 → 4,617 (−2,838) with clicks 16 → 8.
- New entrant worth watching: `/blog/top-10-universities-to-study-medicine-in-georgia/` — 2 → 7,061
  impressions, position 1 → 8, 0 → 109 clicks.
- Other large impression losses: `/blog/individual-property-taxes-georgia-guide/` −1,422,
  `/info/university/georgian-national-university-seu/` −1,361, `/blog/apartment-prices-georgia-tbilisi-batumi/`
  −1,203, `/blog/solo-bank-bogs-premium-branch/` −1,134.
- Other gains: `/blog/georgian-passport-how-easy-is-it-to-get-one/` +2,698 (position 8.1 → 9.7, i.e.
  gained volume while slipping), `/blog/how-to-open-brokerage-account-in-gerogia/` +1,578,
  `/services/crypto-license-georgia/` +951 with position 25.1 → 16.9.

## Keyword block method and what it shows

**Estimate = GSC clicks × the organic CR of the page the query lands on.** Brand terms (`pb`,
`pbservices…`) excluded. Because it multiplies measured clicks by a measured page CR, it is an upper
bound on intent value, not a forecast.

- Best estimated value: `individual entrepreneur georgia` 0.24, `solo bank` 0.13,
  `georgia visa free countries` 0.09, `solo bank georgia` 0.09.
- The `solo bank` / `solo bog` / `bank of georgia solo` cluster draws ~10k impressions into
  `/blog/solo-bank-bogs-premium-branch/`, a page converting at **0.8%** — high demand, near-zero
  conversion.
- Large zero-click impression pools sitting in reach: `georgian passport` 7,710 impr at pos 10.0,
  `how to get a passport` 4,334 at 6.8, `what is a property tax` 3,981 at 8.1, and the crypto-licence
  cluster (`crypto license in georgia` 3,353 @ 17.9, `crypto license georgia` 2,941 @ 16.1,
  `georgia crypto license` 2,764 @ 16.9, `vasp license georgia` 2,648 @ 9.5).

## Method lesson worth keeping

Period-over-period band reporting is only meaningful after the join keys are proven. The homepage
correction changed the headline number by ~50% and inverted the story from "English is collapsing"
to "two pages account for the entire English decline". Prove the join (count matched rows, check the
largest page by impressions is present) before publishing a delta.
