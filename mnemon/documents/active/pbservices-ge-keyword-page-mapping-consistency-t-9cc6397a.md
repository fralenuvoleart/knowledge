---
id: "9cc6397a-2341-4975-ba16-c3e2add8fca1"
title: "pbservices.ge — keyword↔page mapping consistency, the English CTR anomaly, and the 7/28/90-day reporting structure"
description: "Third follow-up to the pbservices.ge band reports: measured test of whether keyword→page mapping is trustworthy enough to merge into one table (top-page impression share per keyword), the language/intent decomposition that explains the sub-benchmark CTR (English 0.47% vs non-English 2.09%), and the recommendation on 7/28/90-day tables with the momentum rules that make them readable."
status: "active"
created_at: "2026-11-10T09:08:56.593Z"
updated_at: "2026-11-10T09:08:56.593Z"
content_hash: "dcad6431f7cb7289b2e2c6aabbd3bbbf66e40ee8b4b37a2a16663bc18baac911"
source_paths:
  - "Documents/Reports/pbservices.ge/gsc-ga4-english-pos2-20-2026-08-12-to-2026-11-07.csv"
session_ids:
  - "91e88af5-f7da-46c0-bb42-b34872805944"
memory_body_ids:
  []
---

# Mapping consistency, the CTR anomaly, and window structure

Third follow-up to the pbservices.ge band reports:
`38606367-98ce-4780-a66b-f0b895cb1e97` (GSC pull + method),
`3cfa20f8-ffb9-4e92-b1a2-79b2380899a5` (GA4 conversions/CR),
`a4699bd5-2dcf-46a1-8fb6-bd7d21b1345e` (ranking synthesis: position vs expected clicks, CTR curve,
keyword value). Those three own the data pull, the conversion definitions and the ranking argument.
This record answers three follow-up questions the owner asked on 10 Nov 2026 and adds the measurements
that were not in any earlier record.

- Window: **12 Aug – 7 Nov 2026** (88 days), Asia/Tbilisi — identical to the three predecessors.
- Artifact: `~/Documents/Reports/pbservices.ge/gsc-ga4-english-pos2-20-2026-08-12-to-2026-11-07.csv`
- Property `https://pbservices.ge/`, GA4 `353738640`; numbers below come from the same two pulls.

## 1. Is the keyword→page mapping trustworthy enough to merge?

**Test (reusable):** for every keyword in the band, take the GSC query×page breakdown and compute the
share of that keyword's impressions landing on its top page. A keyword that puts **≥70%** of its
impressions on one page is "clean" — the mapping is real, not an artefact of averaging across URLs.
Below that, the single row is a blend of several URLs at different ranks and the mapping is a fiction.

Result: **41 of 50 keywords clean, 9 fragmented.** The fragmented ones are two stories:

| Keyword | Pages | Top share | Second share | Top page |
|---|---|---|---|---|
| `pb` | 40 | 40.0% | 15.2% | `/` |
| `corporate services georgia` | 21 | 47.0% | 33.3% | `/` |
| `crypto license in georgia` | 9 | 29.0% | 24.4% | `/services/crypto-license-georgia/` |
| `crypto license georgia` | 9 | 30.0% | 25.2% | `/services/crypto-license-georgia/` |
| `georgia crypto license` | 9 | 32.3% | 29.9% | `/services/crypto-license-georgia/` |
| `vasp license georgia` | 6 | 43.0% | 31.8% | `/services/crypto-license-georgia/` |
| `obtaining a crypto license in georgia` | 8 | 29.7% | 24.8% | `/services/crypto-license-georgia/` |
| `cryptocurrency exchange license georgia` | 5 | 32.2% | 26.7% | `/services/crypto-license-georgia/` |
| `get crypto blockchain license in georgia` | 7 | 28.8% | 27.7% | `/blog/gecrypto-how-to-get-a-crypto-license-in-georgia/` |

The whole crypto cluster is split ~30/25 between `/services/crypto-license-georgia/` (~pos 14) and
`/blog/gecrypto-how-to-get-a-crypto-license-in-georgia/` (~pos 39–41), with
`getting-crypto-license-in-georgia` at ~61 in one case. So "crypto license in georgia at position 17.9"
is not a rank — it is an average across pages anywhere from 14 to 70. `pb` (40 pages) and
`corporate services georgia` (21 pages) are own-brand fragments, not competition.
Effect on the opportunity estimate: all 9 fragmented keywords have **0 clicks**, so they contribute 0.0
either way — the caveat matters for reading the table, not for the ranking of it.

**Merge guidance.** Keyword rows and page conversions can be joined, but **not into one flat table that
anyone will sum.** One page serves many keywords — `solo bank` alone spans six keyword rows, all
landing on `/blog/solo-bank-bogs-premium-branch/` — so a flat join multiplies that page's single
conversion six times.

- For reading: one row per keyword, page CR appended as a lookup column. Never sum the conversion
  column down it.
- For analysis: **one row per page, keywords nested in a cell, page conversions counted once.** This is
  the layout to build.

## 2. Why CTR sits below benchmark: the anomaly is English-only

The earlier report applied a single CTR curve to a mixed population. Decomposing the
cost-of-living page (500 biggest queries = 21% of its 75,987 impressions) shows the page has two
opposite CTRs blended into one:

| Segment | Impressions | Clicks | CTR |
|---|---|---|---|
| Turkish / Arabic / Thai (non-Latin script) | 3,758 | 308 | 8.20% |
| English, country intent | 11,843 | 45 | 0.38% |
| US-state intent ("atlanta", "ga") | 424 | 0 | 0.00% |
| Rental / listing intent | 74 | 1 | 1.35% |
| Branded competitor (numbeo/expatistan) | 50 | 0 | 0.00% |

So the page's "1.07%" is an average of 8.2% and 0.38% and describes nothing. The real finding is that
the page is at ~position 6 for 11,843 English country-intent impressions and earns 45 clicks — 1 per
263 impressions, where 2–3% is normal.

Not a position artefact: position-by-query on that page puts **81.5% of impressions at pos 4–10** and
only 2.8% past pos 20. And it is **site-wide, not one page** — English queries produce 800 clicks from
169,578 impressions (**0.47%**), non-English 4,862 from 232,949 (**2.09%**).

Ruled out: US-state confusion (0.00% but only 2.6% of impressions) and rental/listing junk (0.5%).
Checked: the title is sound ("Cost of Living in Georgia: All Prices (2026 update)"); the meta
description has a broken phrase — *"per month in remains one of the lowest in Europe"* — worth fixing as
a defect but far too small to explain 1-in-263. Note the site returns **403 to a plain fetch (Cloudflare,
`server: cloudflare`)** while a browser-like request returns 200 at 568 KB: any automated check of this
page must send browser headers or it will "audit" an error page.

**Leading hypothesis, explicitly unverified:** English informational SERPs answer these queries above
the organic results, so a position-6 entry is bypassed. GSC cannot show that; a live SERP check on two
or three queries should precede any action on it. Consequence: the earlier "1,236 clicks missing" for
that page is likely overstated, because it applies one language's CTR curve to a mixed population. The
direction holds, the size does not.

## 3. Window structure: 28/28 and 90/90, not 7/7

The proposed 7 / 30 / 90 layout with a change column each is directionally right, but at this volume the
shortest window is noise. 129 pages produced 4,537 clicks in 88 days — ~361/week, ~2.8 clicks per page
per week; Poisson noise on 3 clicks is roughly ±60%. A "clicks −2 vs previous 7" on a page that had 3 is
not a signal. Only the homepage (~75 clicks/week) and the cost-of-living page (~65/week) can carry a
weekly comparison.

| Window | Purpose | Sort by | Change column |
|---|---|---|---|
| 28 days vs previous 28 | the workhorse | position | Δ position, Δ clicks |
| 90 days vs previous 90 | the baseline | impressions | Δ position |
| 7 days, top 10 pages only | early alarm | position | Δ position |

Rules that matter more than the layout:
- Measure momentum in **position**, not clicks, below ~20 clicks/week.
- Always show impressions next to clicks so an impression drop is distinguishable from a CTR drop.
- End the 7-day window at the **data cut-off (7 Nov)**, not today — GSC's last ~3 days are unfinalised
  and a naive "last 7 days" compares a partial week against a full one.
- Two windows × two deltas = four extra columns per metric; three windows in one table stops being
  readable. One table per window.
