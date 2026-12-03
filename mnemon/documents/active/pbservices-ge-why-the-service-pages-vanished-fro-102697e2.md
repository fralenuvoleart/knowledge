---
id: "102697e2-76d8-484c-8cc2-4b93e3c479ad"
title: "pbservices.ge — why the service pages vanished from the opportunity table, the top-3 \"Prize\" rescoring, page→keyword mapping, and the Docs-API delivery blockers"
description: "Sixth pbservices.ge follow-up: the user-reported gap that the most important service pages were missing from the ranked opportunity list, the CTR-gap vs top-3-prize diagnosis that explains it, the rebuilt service-inclusive ranking with keyword column, the two page-level findings (cost-of-living converts zero 88d; misspelled brokerage URL), and the Google Docs API/permission walls hit when delivering the report as a Doc."
status: "active"
created_at: "2026-11-11T07:27:15.263Z"
updated_at: "2026-11-11T07:27:15.263Z"
content_hash: "d55582b6fb70f7a0cb80154982129551c54aa904db8cf7d3fd05ad1abb6c037c"
source_paths:
  - "Documents/Reports/pbservices.ge"
session_ids:
  - "3ba24b04-c1d1-4623-8112-4759900dcda7"
memory_body_ids:
  []
---

# A scoring formula that hides the pages you most need to optimise

Sixth follow-up to the pbservices.ge band reports, and a correction to the ranking published in
`2bf76dbe-ea37-4ffd-9b57-bcc2d22cae2f`. That document still owns the gap-clicks formula, the
benchmark-CTR curve, the shrinkage rule and the ~115-lead band ceiling. This record covers only what
its delivered top-12 list got wrong and what fixing it revealed.

Windows unchanged: current 28d = 11 Oct–7 Nov 2026, previous 28d = 13 Sep–10 Oct 2026; 88d =
12 Aug–7 Nov 2026 vs 16 May–11 Aug 2026. GSC `https://pbservices.ge/`, GA4 `353738640`. English band,
position 2–20, brand excluded. Sheet tabs used: `Summary`, `Pages`, `Keywords`.

## The complaint that exposed the defect

The user read the top-12 and said the **most important services to optimise were missing**. He was
right, and the cause was the score, not the data.

Scoring by **CTR gap** (`impressions × benchmark CTR for the position − actual clicks`) measures one
thing only: clicks lost to a weak snippet at the current rank. A page that already beats its position
benchmark scores **zero** on it, however commercially important it is. `/services/bank-account-georgia/`
converts at 2.63% where ~1.85% is normal for position 7 — so it scored 11 gap clicks while
`/blog/georgias-ten-best-banks/` scored 451. The service pages' real problem is **demand, not snippets**:
1,254 impressions against 17,541 for the cost-of-living article. The formula could not see that.

**The two levers, stated for reuse:**

| Lever | Question it answers | Who it rewards |
|---|---|---|
| CTR gap (at current position) | who is losing clicks to snippet quality | blog/informational pages with high impressions and sub-benchmark CTR |
| Top-3 prize (rank-gain only) | who gains if they reach position 3 | service pages with real commercial intent and existing demand |

An opportunity ranking built on one lever will systematically drop the other category. Publish both,
or say plainly which one the list is sorted by.

## The rescored, service-inclusive ranking

**Prize** = `(impressions × 11% benchmark CTR for position 3) − actual clicks`, times the page CR
(shrunk toward the 4.8% English median, 30-session prior). This is a **rank-gain** score: it ignores
the page's current CTR entirely, so a page already outperforming its snippet still scores.

| # | Page | Keyword(s) | Impr 28d | Pos | CTR | CR | Prize |
|---|---|---|---|---|---|---|---|
| 1 | /blog/how-to-open-a-bank-account-in-georgia/ | open a bank account in georgia; bank of georgia open account for foreigners | 4,022 | 8.0 | 0.65% | 7.7% | 31.9 |
| 2 | /blog/georgian-passport-how-easy-is-it-to-get-one/ | georgian passport; georgia passport | 7,175 | 9.7 | 0.07% | 3.9% | 30.5 |
| 3 | /blog/cost-of-living-in-georgia-prices/ | cost of living in georgia; georgia cost of living | 17,541 | 6.3 | 1.19% | 1.3% | 22.1 |
| 4 | / (homepage) | pb services (brand) | 4,809 | 5.7 | 6.24% | 9.2% | 21.0 |
| 5 | /blog/georgias-ten-best-banks/ | banks in georgia; bank of georgia alternatives | 8,627 | 5.2 | 0.78% | 2.2% | 19.0 |
| 6 | /blog/solo-bank-bogs-premium-branch/ | solo bank; solo bank georgia | 7,258 | 7.9 | 0.43% | 2.4% | 18.4 |
| 7 | /info/university/georgian-national-university-seu/ | seu; seu portal | 3,521 | 7.2 | 0.00% | 4.4% | 16.9 |
| 8 | /services/crypto-license-georgia/ | crypto license in georgia; vasp license georgia | 3,908 | 16.9 | 0.18% | 3.8% | 16.0 |
| 9 | /blog/weather-in-georgia/ | georgia temperature; tbilisi climate | 4,617 | 7.4 | 0.17% | 3.0% | 15.0 |
| 10 | /services/bank-account-georgia/ | open bank account in georgia remotely | 1,254 | 6.8 | 2.63% | 13.8% | 14.5 |
| 11 | /blog/how-to-open-brokerage-account-in-gerogia/ | how to open brokerage account in georgia | 3,491 | 16.9 | 0.32% | 3.7% | 13.8 |
| 12 | /blog/internet-in-georgia/ | internet in georgia | 3,317 | 7.7 | 0.33% | 3.6% | 12.7 |

Band sum under this score: **535** (vs 115 under the CTR-gap score) — because the prize baseline is
position 3 for every page rather than the page's own position. The two totals are not comparable and
neither is a forecast.

**Page→keyword column.** Added on request. The join is GSC query×page, keeping for each page the
queries with meaningful impressions, `-` where the mapping is too fragmented to name. It is the only
way the table can be acted on: a ranked page with no query behind it has no rewrite target. Where the
queries are fragmented across several URLs (crypto, corporate services), the keyword cell is a summary
and the rank shown is an average across pages — see `9cc6397a-2341-4975-ba16-c3e2add8fca1`.

**Keyword rows point at a page too.** The user asked which URL to optimise for each keyword row. The
`Keywords` tab answers it by construction: cost of living → `/blog/cost-of-living-in-georgia-prices/`,
seu → `/info/university/georgian-national-university-seu/`, georgian passport and how to get a passport
→ `/blog/georgian-passport-how-easy-is-it-to-get-one/`. Query-level rows are only actionable with their
landing page attached.

## Two findings that fell out of rebuilding it

- **The cost-of-living article converts nothing, confirmed twice.** 17,541 impressions, 208 clicks,
  82 organic sessions, **0 conversions** in 28d; 0 across the 88d window as well. It is simultaneously
  the most-visible and the least-productive page in the band, and it is one of the strongest AI-citation
  performers (7,123 AI impressions). Answer to the user's direct question: yes — AI visibility there
  produces no leads, so the fix is a next step on the page, not more visibility.
- **`/blog/how-to-open-brokerage-account-in-gerogia/` is misspelled** (`gerogia`). It has likely carried
  the wrong slug since publication; at 3,491 impressions and position 16.9 it is worth a redirect review
  rather than a silent rename. Live instance of the URL-as-identity problem: the slug, the canonical and
  any inbound links all inherit the typo.

## Delivery blockers (environment facts, not analysis)

The user asked for the findings as a Google Doc. Two walls, in order:

1. `docs.googleapis.com` was **not enabled** in Cloud project `1086880365517` → `403 … has not been used
   in project … or it is disabled`. The Sheets API was already enabled in the same project, which is why
   the workbook worked.
2. After the user enabled it, the error became `403 The caller does not have permission` — a service
   account cannot create files in a personal Drive. It can only edit a file **explicitly shared** with
   `pbs-service-account@pb-services-1729760938249.iam.gserviceaccount.com` (Editor). The Sheet only
   worked once it was shared the same way.

Unblock: create a blank Doc, share it with that address as Editor, then write into it. The document body
(≈1,100 words, six sections, ranking table, scoring method) was prepared before the 403 and needs no
rework — the content was never the blocker. Fallbacks if sharing is unwanted: a text tab in the existing
workbook (Sheets access works), or a local `.docx` under `~/Documents/Reports/pbservices.ge/` for the user
to upload.

## Files

- `Documents/Reports/pbservices.ge/` — report output directory for this site.
- Sheet tabs `Summary` (band totals), `Pages` (EN pages, pos 2–20, 28d), `Keywords` (EN queries, 88d).
- Note: a scripted read failed with `FileNotFoundError: /tmp/opp.json` — the ranking was rebuilt from a
  fresh pull rather than a cached intermediate. Do not assume a temp artifact survives between steps.
