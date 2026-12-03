---
id: "3cfa20f8-ffb9-4e92-b1a2-79b2380899a5"
title: "pbservices.ge — GA4 conversions and CR for the GSC position 2–20 English band (12 Aug – 7 Nov 2026)"
description: "GA4 layer added to the GSC English 2–20 band report for pbservices.ge: how conversions/CR were defined (key events, landing-page attribution, organic + host filters), site and band totals, which band pages actually convert, and the accuracy caveats that block keyword-level conversion numbers."
status: "active"
created_at: "2026-11-10T08:48:52.823Z"
updated_at: "2026-11-10T08:48:52.823Z"
content_hash: "0682cb262c1fc71506236229028f2acff8dcae8fed36efe3769e0e6734186846"
source_paths:
  []
session_ids:
  - "06c5b2f8-f082-4031-acda-e09926573f24"
memory_body_ids:
  []
---

# pbservices.ge — conversions and CR for the GSC English 2–20 band (GA4)

Follow-up to `38606367-98ce-4780-a66b-f0b895cb1e97` (the GSC half: which English queries and pages
sit in position 2–20). This record adds the GA4 conversion layer the owner asked for on 10 Nov 2026
("how many conversions and CR each page brought … be accurate"). The GSC half is unchanged; read both.

- Window: **12 Aug – 7 Nov 2026** (88 days), time zone Asia/Tbilisi — identical to the GSC pull, so the
  two halves line up. GA4 finalises ~2 days late, GSC ~3.
- Property: `353738640` "PB services - GA4" (account `115445763`, "PB services", read-only).
- Durable artifact: `~/Documents/Reports/pbservices.ge/gsc-ga4-english-pos2-20-2026-08-12-to-2026-11-07.csv`
  (103 rows: GSC impressions/clicks/position per page for both the organic and all-channel GA4 columns).
  The GSC-only predecessor CSV is `gsc-english-pos2-20-2026-08-12-to-2026-11-07.csv`.

## Definitions — the part that has to be stated or the numbers get misread

- **Conversions = GA4 key events.** Six events were firing: `FRL_submit_service` 819,
  `FRL_submit_popup` 436, `FRL_submit_contact_page` 75, `FRL_submit_calendly` 29 (1,359 form leads)
  plus `FRL_click_cta_top_whatsapp` 663 and `..._telegram` 513 (1,176 chat clicks).
- **Attribution is landing page**, not "page viewed": a conversion counts on the page the session
  landed on. That is what makes per-page CR comparable to the GSC page list.
- **CR is GA4's session key-event rate** — sessions that fired ≥1 key event ÷ sessions — not
  conversions ÷ sessions. One session can fire two events, so the two ratios differ slightly.
- **Columns are Organic Search sessions only**, to match the organic GSC list; the all-channel figures
  were carried alongside in the CSV for context.
- **Filtered to host `pbservices.ge`.** Left-unfiltered, the host dimension showed
  `pbservices-ge.translate.goog` (433 sessions) and `stg-pbservicesge-staging.kinsta.cloud`
  (78 sessions, 4 key events) inflating totals; both are excluded.

## Totals for the window

| Slice | Sessions | Conversions |
|---|---|---|
| Site, organic search | 20,480 | 600 (2.9%) |
| Site, all channels | 52,107 | 2,531 (4.9%) |
| English pages in the 2–20 band (matched, organic) | — | 345 |
| Same band, all channels | — | 1,333 |

215 English pages in the band; 204 matched a GA4 landing page, 162 had at least one organic session.

## What the numbers say

- **The band buys reach, not leads.** Blog pages with 9k–76k impressions convert at 0–1%.
  `/blog/cost-of-living-in-georgia-prices/` — 75,987 impressions, 383 organic sessions, **0** organic
  conversions. `/blog/tbilisi-neighborhoods/` 172 sessions / 0. `/blog/when-are-the-holidays-in-georgia/`
  213 sessions / 0.
- **Two URLs carry 264 of the band's 345 organic conversions:** the homepage (155 conv / 1,275 sessions,
  9.6% CR, pos 6.8) and `/services/bank-account-georgia/` (109 conv / 724 sessions, 13.3% CR, pos 8.2).
- **Small-but-converting service pages** are the scalable pattern: `/services/company-registration-georgia/`
  7 conv / 44 sessions (6.8%, pos 18.2), `/free-consultation/` 6 conv / 16 sessions (37.5%, pos 12.2),
  `/real-estate-georgia/` 5 conv / 8 sessions (37.5%), `/services/individual-entrepreneur-georgia/`
  4 conv / 62 sessions (4.8%, pos 12.3). Low traffic, high intent — ranking these up is worth more than
  another informational post.
- `/blog/how-to-open-a-bank-account-in-georgia/` is the one blog post with a service-grade rate:
  6 conv / 134 organic sessions (4.5%) on 18,142 impressions, and it ranks 8.4 — the best existing
  blog→service bridge on the site.
- The crypto-licence cluster from the GSC half converts too rarely to rescue the CTR problem:
  `/services/crypto-license-georgia/` 26 organic sessions, 0 organic conversions (2 all-channel),
  at position 19.9.

## Accuracy limits to repeat whenever this is quoted

- **GA4 has no query dimension**, so per-keyword conversions do not exist. Only the page list carries
  conversions; the keyword list stays GSC-only. The defensible estimate, if ever needed, is
  GSC clicks per keyword × the CR of the landing page — and it must be labelled an estimate.
- **GSC clicks and GA4 sessions are not a funnel.** 816 clicks vs 383 organic sessions on the
  cost-of-living page is normal (consent, redirects, bounces before the hit), not a data error.
  Never divide one by the other to "check" the other system.
- **53 band pages had zero organic sessions** because traffic reaches them internally rather than by
  landing — they are not broken, they are simply not entry points.
