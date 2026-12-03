---
id: "2bf76dbe-ea37-4ffd-9b57-bcc2d22cae2f"
title: "pbservices.ge — the 28d opportunity score (gap clicks × shrunk CR), the ranked page/keyword list it produced, and GEO priority (11 Oct – 7 Nov 2026)"
description: "Fifth follow-up to the pbservices.ge band reports: the explicit scoring formula behind the opportunity ranking (benchmark CTR curve, gap clicks, CR shrunk toward the 4.8% English median with a 30-session prior), why the figure is a ceiling and page/keyword lists must never be summed, the delivered top-12 list and ~115-lead band ceiling, the GEO finding that AI-cited pages are not the converting pages, and the Google Sheets title-row-above-header table defect."
status: "active"
created_at: "2026-11-10T10:58:01.721Z"
updated_at: "2026-11-10T10:58:01.721Z"
content_hash: "c55e58a64823ce3a37d37a6f5e72130e252855da69a017a4a2d11f28d4109be5"
source_paths:
  []
session_ids:
  - "0c6b0887-30f1-496d-8f8a-ad51021144ba"
memory_body_ids:
  []
---

# The opportunity score, and what it deliberately does not claim

Fifth follow-up to the pbservices.ge band reports. It inherits the data pull and conventions of:

- `38606367-98ce-4780-a66b-f0b895cb1e97` — GSC English position 2–20 pull, method, 88-day window
- `3cfa20f8-ffb9-4e92-b1a2-79b2380899a5` — GA4 conversions and CR definitions
- `a4699bd5-2dcf-46a1-8fb6-bd7d21b1345e` — ranking synthesis (position vs expected clicks, CTR curve)
- `9cc6397a-2341-4975-ba16-c3e2add8fca1` — mapping consistency, the English CTR anomaly, 7/28/90-day structure
- `a2b09746-025b-4ee1-b9cc-245483fab957` — 28d momentum baseline, language segment split

Those five own the 88-day analysis, the CTR curve and the momentum rules. This record covers only
what the **delivered ranking** adds: the formula as published, the numbers it produced, its stated
limits, and one Sheets defect that keeps recurring.

Windows: current 28d = 11 Oct–7 Nov 2026, previous 28d = 13 Sep–10 Oct 2026. GSC
`https://pbservices.ge/`, GA4 `353738640`. English band only, position 2–20, brand terms excluded.

## The formula as it was published

Two steps, and the second is where the trust is won or lost.

**1. Gap clicks** = `impressions × benchmark CTR for that position − actual clicks`.

The benchmark is an **industry curve**, not the site's own measured curve from `a4699bd5`:

| Position | 2 | 3 | 4 | 5 | 6–7 | 8–10 | 11–15 | 16–20 |
|---|---|---|---|---|---|---|---|---|
| CTR | 15% | 11% | 8% | 6% | 4.5–3.5% | 2.8–2% | 1.2% | 0.6% |

State the substitution when quoting the number: the site's real pooled CTR at 6–11 is 0.24%, so the
industry curve prices the same position far higher. The ranking is directionally sound either way,
but the lead counts are upper bounds by construction.

**2. Leads/28d** = `gap clicks × the page's CR`, with **CR shrunk toward the 4.8% English median using a
30-session prior**. The shrinkage is the important part and the reason the list is usable: without it
`/blog/bank-account/` (1 session, 1 conversion, 100% CR) outranks everything. With it, a 1-session page
cannot claim a 100% rate. Keywords use the identical formula at query level, taking the CR of the page
the query lands on.

**Limits, stated in the deliverable and not to be dropped in reuse:**

- It is a **ceiling, not a forecast** — it assumes you reach benchmark CTR at the current rank and that
  traffic converts at today's rate. Neither is guaranteed.
- **Page rows and keyword rows overlap and must never be added together.** One page serves many
  keywords; summing both lists double-counts the same lead.
- CR is English-median based, so it under-scores Russian traffic (1.4% CR, much higher volume).

## What the score produced

Top of the page list, 28d: `georgias-ten-best-banks` 9.7 leads (8,627 impr, pos 5.2, 0.78% CTR),
`/contact/` 9.0, `cost-of-living-in-georgia-prices` 7.5 (17,541 impr, 581 gap clicks), the
bank-account how-to 6.6, `georgian-passport` 5.4, the SEU page 5.4, `/about/` 5.0, `weather` 4.6,
`solo-bank-bogs-premium-branch` 4.1. Top of the keyword list: `cost of living in georgia` 12.8 leads,
`seu` 10.9, `georgian passport` 7.4.

**Band ceiling ≈ 115 extra leads/28d against 78 delivered** — the number that frames the whole file as
a landing/output problem rather than a reach problem.

## The structural findings that outrank the ranking

- **98 of 116 band pages produced zero organic conversions in 28 days.** Reach is not the constraint.
- English and Russian have near-equal visibility (207k vs 232k impressions) but English earns 1,409
  clicks against 3,327 and converts 4.8% against 1.4%. The traffic that converts is the traffic that
  isn't arriving.
- English conversions 200 → 148 come from two pages: homepage 72 → 38,
  `/services/bank-account-georgia/` 28 → 18. The latter disagrees with itself — clicks up 18 → 33 while
  sessions fell 191 → 111 — so it is a tracking or URL question, not a trend. Flagged as such, not
  optimised around.

## GEO: visibility and revenue sit on different pages

The pages winning AI answers — cost-of-living (7,123 appearances), the SEU page (6,764), four Russian
blog posts — are informational and convert near zero. The traffic that converts arrives from
assistants onto the homepage and the two service pages (AI Assistant channel: 170 sessions, 36 key
events, 18.8% CR, versus 2.0% for Organic Search). AI features produced 131,777 text-based impressions
in three months, ~10% of web impressions.

So the GEO recommendation is not "rank in more AI answers" but **put a next step on the pages AI already
cites**. The SEU page is the extreme case: 6,764 AI appearances, 3,521 web impressions, **zero clicks** —
it cannot win the portal intent and should stop competing for it. Note the two AI data sources measure
different things (GSC AI appearances vs GA4 arrivals) and must not be compared as one funnel.

## Reusable defect: a title row above a header row, converted to a table

Three Summary blocks carried a section label directly above the header row. When such a range is
converted to a Google Sheet table, Sheets takes the **title as the header**, pushing real headers down
one row and shifting every value with them — the table's row numbers then disagree with the cells.

The values API cannot see table objects, only cells, so the misalignment cannot be confirmed remotely;
the range has to come from the user or be inferred from where the offset fell. Fix applied: shift the
block up one row so label = row above the table, header = the table's header row.

**Durable fix, recommended and not yet applied:** drop the separate label row and fold the label into
the header cell — `Channel (GA4, 28d)` instead of a `Channel` header with a title above it. That makes
every block safe to convert without any row ever shifting.
