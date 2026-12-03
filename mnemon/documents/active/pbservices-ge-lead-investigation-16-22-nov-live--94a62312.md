---
id: "94a62312-b442-442e-bfad-32fb4b9b67eb"
title: "pbservices.ge lead investigation — 16–22 Nov live cross-analysis and owner summary (23 Nov 2026)"
description: "Live 16–22 Nov vs 9–15 Nov cross-analysis, Sep→Nov pace RU vs EN and Yandex vs Google Ads breakdown, 22 Nov Kinsta form verification, and owner summary deliverable (PBS_Lead_Decline_Answer_2026-11-23.md)."
status: "active"
created_at: "2026-11-23T06:39:55.239Z"
updated_at: "2026-11-23T06:39:55.239Z"
content_hash: "467c648d9491ab9308a1874b6eb6c424c790a4df213cde7154917e85da6c1c88"
source_paths:
  []
session_ids:
  - "f4577420-989e-4c4d-bb2d-6dbc6ac0663b"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — 16–22 Nov live cross-analysis & owner summary (23 Nov 2026)

Follows `b7c376ce-9b2c-4b9c-beb8-36b065e59c82` (23 Nov RU demand / rank loss / May→Sep lag) and `b68103b6-d414-4abd-8e29-43c709448a7c` (15 Nov second correction). Captures the live `16–22 Nov` cross-analysis and final owner summary in `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/PBS_Lead_Decline_Answer_2026-11-23.md` and `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.2026-11-23.md`.

## Live cross-analysis: `9–15 Nov` vs `16–22 Nov 2026`

Sources: Monday.com live API (board `18392721321`, `monday_leads.py` rules), Google Ads `5963609731`, GA4 `353738640` (Asia/Tbilisi), GSC `https://pbservices.ge/` (provisional 6-day window `16–21 Nov`).

| Metric | 9–15 Nov | 16–22 Nov | % change |
|---|---:|---:|---:|
| Monday webform leads (total) | 93 | 74 | −20.4% |
| — Google Ads webforms | 35 | 40 | +14.3% |
| — Google organic webforms | 22 | 13 | −40.9% |
| — Yandex Ads webforms | 17 | 9 | −47.1% |
| — Direct / none webforms | 15 | 6 | −60.0% |
| Monday all board items (incl. WA & TG) | 127 | 117 | −7.9% |
| — Telegram leads | 9 | 21 | +133.3% |
| — WhatsApp leads | 22 | 19 | −13.6% |
| Google Ads clicks | 587 | 600 | +2.2% |
| Google Ads conversions | 46.0 | 45.0 | −2.2% |
| GA4 Organic Search sessions | 1,238 | 1,289 | +4.1% |
| GA4 Direct sessions | 1,006 | 1,128 | +12.1% |
| GSC total clicks / day | 138.0 | 130.2 (6d) | −5.7% |
| GSC total impressions / day | 8,738 | 7,091 (6d) | −18.9% |

### Key findings (`16–22 Nov`)

1. **Lowest webform week since early August (`74`), driven by organic, Yandex Ads, Direct, and a Giorgoba weekend cliff.** Mon–Fri (`16–20 Nov`) Google Ads brought `36` webforms (`5–9/day`, steady at `6.7` leads/100 clicks; budget-lost IS `0.0%–4.6%/day`). The drop hit Sat 21 (`3` leads) and Sun 22 Nov (`1` lead across all channels) ahead of Giorgoba (`23 Nov`, Georgian national holiday).
2. **GA4's +4.1% organic session rise is a holiday-calendar illusion.** `/ru/blog/proizvodstvennyj-kalendar-gruzii/` rose `247` → `340` (+37.7%) and `/ru/resursy-po-gruzii/proizvodstvennyi-kalendar/` rose `37` → `49` (+105 calendar visits total), while commercial pages softened (e.g. `/services/bank-account-georgia/` `34` → `27`, −20.6%).
3. **Organic and Direct visitors converted less from Thu 19 Nov onward.** Direct webforms were `0` for four consecutive days (`19–22 Nov`) despite normal GA4 Direct sessions (`101–158/day`).
4. **Yandex Ads webforms nearly halved (`17` → `9`, −47.1%)**, driving a −50.0% drop on `/ru/` webforms (`22` → `11`). No Yandex Ads connector is available to verify clicks/spend.
5. **Channel shift to Telegram (`9` → `21`, +133.3%)** cushioned total board leads to −7.9%.
6. **Site/form fault ruled out:** the 22 Nov Kinsta performance report (`/home/francesco/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_20261122_performance.md`) confirmed `26/26` (100.0%) sent forms succeeded with `0` errors and passing speed; minor site issues combined risk under 1 lead/week.

## Sep → Nov 2026 pace breakdown (RU vs EN, Yandex Ads vs Google Ads)

Source: Monday.com `monday_export_2026-11-21.csv` (Nov pace = `1–20 Nov × 1.5`).

| Segment | Sep 2026 | Oct 2026 | Nov pace | Sep → Nov pace % |
|---|---:|---:|---:|---:|
| Russian leads (all channels) | 240 | 173 | ~155 | −35.4% |
| English leads (all channels) | 282 | 290 | ~236 | −16.3% |
| Yandex Ads | 108 | 63 | ~59 | −45.4% |
| Google Ads | 192 | 192 | ~183 | −4.7% (steady) |
| Google organic | 113 | 88 | ~69 | −38.9% |

- Russian leads fell more than twice as hard as English (−35.4% vs −16.3%) due to the combined drop in Russian Google service clicks (−77.4% Apr→Oct) and Yandex Ads (−45.4% Sep→Nov pace).
- Google Ads stayed steady (`192` → `192` → `~183` pace, +14.3% last week); avoid framing the decline as a broad "Ads drop"—name Yandex Ads specifically.

## Open next steps

1. Check Yandex Direct manually for `16–22 Nov` to verify whether clicks/spend fell alongside the `17` → `9` webform drop.
2. Re-check `24–26 Nov` after Giorgoba and review the 26 Nov performance report for a full 7-day form funnel.
