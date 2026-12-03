---
id: "82a20626-03c5-43c1-a809-23d1c6c9e962"
title: "pbservices.ge lead investigation — 16–22 Nov 2026 weekly cross-analysis"
description: "Live cross-analysis of 9–15 Nov vs 16–22 Nov 2026 for pbservices.ge: webforms fell −20.4% (93→74) on Google organic, Yandex Ads, Direct, and pre-Giorgoba weekend drops, while Google Ads held (+14.3%) and Telegram jumped (+133.3%)."
status: "active"
created_at: "2026-11-23T06:06:12.424Z"
updated_at: "2026-11-23T06:06:12.424Z"
content_hash: "4d064c2fa870be3975b8d3f076b79ecc2df3add12d00050de02c79bb757f4ca6"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.2026-11-23.md"
session_ids:
  - "06071944-ef6f-4fcc-93a8-fd33250f33fb"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — 16–22 Nov 2026 weekly cross-analysis

Follows `b7c376ce-9b2c-4b9c-beb8-36b065e59c82` (earlier 23 Nov findings on RU demand, `/ru/uslugi/` rank loss, and May-vs-Sep lag) and records the live `9–15 Nov` vs `16–22 Nov 2026` cross-analysis added to `~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.2026-11-23.md`.

## Headline

Web form leads fell **−20.4%** (`93` → `74`) in `16–22 Nov 2026` — the lowest week since early August — driven by drops in Google organic (`−40.9%`), Yandex Ads (`−47.1%`), and Direct (`−60.0%`), plus a weekend cliff ahead of the **23 Nov Giorgoba** holiday. Google Ads held up (`+14.3%`) and Telegram jumped (`+133.3%`), cushioning total Monday board leads to **−7.9%** (`127` → `117`).

## Cross-source metrics (`9–15 Nov` vs `16–22 Nov 2026`)

*Sources: Monday.com live API (board `18392721321`, `monday_leads.py` rules), Google Ads `5963609731`, GA4 `353738640` (Asia/Tbilisi), GSC `https://pbservices.ge/` (provisional — `16–21 Nov` 6 days, 22 Nov not yet finalized).*

| Metric | 9–15 Nov | 16–22 Nov | % change |
|---|---:|---:|---:|
| **Monday webform leads (total)** | **93** | **74** | **−20.4%** |
| — Google Ads webforms | 35 | 40 | +14.3% |
| — Google organic webforms | 22 | 13 | **−40.9%** |
| — Yandex Ads webforms | 17 | 9 | **−47.1%** |
| — Direct / none webforms | 15 | 6 | **−60.0%** |
| **Monday all board items (incl. WA & TG)** | **127** | **117** | **−7.9%** |
| — Telegram leads | 9 | 21 | **+133.3%** |
| — WhatsApp leads | 22 | 19 | −13.6% |
| **Google Ads clicks** | 587 | 600 | +2.2% |
| **Google Ads conversions** | 46.0 | 45.0 | −2.2% |
| **GA4 Organic Search sessions** | 1,238 | 1,289 | +4.1% |
| **GA4 Direct sessions** | 1,006 | 1,128 | +12.1% |
| **GSC total clicks / day** | 138.0 | 130.2 *(6d)* | −5.7% |
| **GSC total impressions / day** | 8,738 | 7,091 *(6d)* | **−18.9%** |

## Key findings

1. **Google Ads held steady Mon–Fri; only the pre-holiday weekend dropped.** Mon–Fri (`16–20 Nov`) delivered `36` Google Ads webforms (`5–9/day`, `6.7` leads per 100 clicks) with low budget-lost impression share (`0.0%–4.6%/day`). The cliff hit on Sat 21 (`3` leads) and Sun 22 Nov (`1` lead total across all channels) ahead of Giorgoba (23 Nov).
2. **GA4's +4.1% organic session rise is a holiday-calendar illusion.** `/ru/blog/proizvodstvennyj-kalendar-gruzii/` rose `247` → `340` sessions (`+37.7%`) and `/ru/resursy-po-gruzii/proizvodstvennyi-kalendar/` rose `37` → `49` (`+105` calendar visits total). Meanwhile commercial organic traffic softened on top service pages such as `/services/bank-account-georgia/` (`34` → `27`, `−20.6%`).
3. **Organic and Direct conversion weakened sharply from Thu 19 Nov.** Service-page GSC clicks stayed flat (`26` EN + `52` RU in 6 days vs `27` EN + `36` RU in prior 7 days) and GA4 Direct sessions remained normal (`101–158/day`), yet Google organic webforms fell `22` → `13` (`−40.9%`) and Direct webforms hit `0` for four consecutive days (`19–22 Nov`).
4. **Yandex Ads webforms fell nearly in half (`17` → `9`, `−47.1%`)**, driving a `−50.0%` drop in `/ru/` webforms (`22` → `11`). No Yandex Ads connector is available to distinguish click/spend drop from conversion drop.
5. **Channel shift to Telegram (`9` → `21`, `+133.3%`)** offset much of the webform decline at the total-board level.

## Open follow-ups

- Check Yandex Direct for `16–22 Nov` to see whether clicks/spend dropped alongside the `17` → `9` webform decline.
- Re-check `24–26 Nov` post-Giorgoba and review the 26 Nov performance report for a full 7-day form funnel.
- Optional: write refreshed owner summary (`PBS_Lead_Decline_Answer_2026-11-23.md`) consolidating all 23 Nov findings.
