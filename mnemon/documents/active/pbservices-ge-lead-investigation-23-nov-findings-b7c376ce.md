---
id: "b7c376ce-9b2c-4b9c-beb8-36b065e59c82"
title: "pbservices.ge lead investigation — 23 Nov findings: RU demand drop, /ru/uslugi/ rank loss, and May-vs-Sep organic lead lag"
description: "Closes 3 open items from HANDOFF.2026-11-23.md: Russian search demand fell 17.6–63.6% (Aug–Oct), /ru/uslugi/ traffic drop is pure ranking loss (no indexing block), and May's GSC drop hit low-converting blog traffic while EN service pages masked RU losses until Sep."
status: "active"
created_at: "2026-11-23T05:38:45.618Z"
updated_at: "2026-11-23T05:38:45.618Z"
content_hash: "60613b385d2e237805c0c58075281283bb5bff4780260799f7dcf971798e1aa6"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.2026-11-23.md"
  - "~/code/knowledge/projects/pbservices/lead-investigation/monday_export_2026-11-21.csv"
  - "~/code/knowledge/projects/pbservices/lead-investigation/monday_leads.py"
session_ids:
  - "557d8fbe-26de-4ef2-a093-7b5a5aa12c4b"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — 23 Nov 2026 organic & Russian demand findings

Follows `57618981-7313-4682-a0b5-4025bc6743a1` (16 Nov layer) and `b68103b6-d414-4abd-8e29-43c709448a7c` (15 Nov second correction), closing three open items from `~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.2026-11-23.md`:

1. **Russian search demand dropped sharply (Aug → Oct 2026)**, matching the English demand drop.
2. **Russian `/ru/uslugi/` traffic loss is pure ranking loss**, not an indexing, canonical, or crawl block.
3. **Total organic leads held up until September despite May's GSC click drop** because the May–Jun drop hit mostly low-converting blog posts while English `/services/` pages stayed strong through August, masking the earlier Russian service drop.

## 1. Russian-language search demand (Open item 1)

*Source: Google Ads Keyword Planner (account `5963609731`, worldwide monthly searches, `2025-11` to `2026-10`; Nov not yet published).*

Russian demand fell **17.6% to 63.6%** from August to October across core commercial queries:

| Russian keyword | Jul 2026 | Aug 2026 | Sep 2026 | Oct 2026 | Aug → Oct % |
|---|---:|---:|---:|---:|---:|
| `внж грузии` | 2,400 | 1,900 | 1,600 | 1,300 | −31.6% |
| `открыть компанию в грузии` | 170 | 110 | 90 | 40 | −63.6% |
| `ип в грузии` | 480 | 480 | 390 | 320 | −33.3% |
| `открыть ип в грузии` | 480 | 590 | 480 | 390 | −33.9% |
| `открыть счет в грузии` | 210 | 170 | 140 | 140 | −17.6% |
| `налоги в грузии` | 260 | 260 | 260 | 210 | −19.2% |

(`счет в банке грузии` has only ~10 searches/month; `открыть счет в грузии` is the main Russian phrasing.)

## 2. Russian `/ru/uslugi/` ranking loss (Open item 4)

*Source: Google Search Console `https://pbservices.ge/` — URL Inspection (23 Nov 2026) and Search Analytics (`2026-04-01`–`2026-04-30` vs `2026-10-21`–`2026-11-20`).*

- **No technical indexing fault:** All five main dropped pages (`/ru/uslugi/vnzh-v-gruzii/`, `/ru/uslugi/lichnyj-schet-v-gruzinskom-banke/`, `/ru/uslugi/nalogovoe-rezidentstvo-gruzii/`, `/ru/uslugi/buhgalterskie-uslugi-v-gruzii/`, `/ru/uslugi/individualnyj-predprinematel/`) are `Submitted and indexed`, self-canonical, allowed in `robots.txt`, and crawled cleanly in November.
- **Concrete position drops:**
  - `/ru/uslugi/vnzh-v-gruzii/`: `211` → `71` clicks (−66.4%), avg position `5.4` → `8.4`. `как получить внж в грузии` fell `5.0` → `7.7` (impressions `1,205` → `474`, −60.7%); `внж в грузии для россиян` fell `5.3` → `10.5` (`295` → `38`, −87.1%).
  - `/ru/uslugi/lichnyj-schet-v-gruzinskom-banke/`: `99` → `22` clicks (−77.8%), avg position `8.2` → `18.8`. `открытие счета в грузии` fell `10.3` → `17.6`, dropping off page 1 for most banking queries.
- **Minor cleanup items found:**
  - `/ru/uslugi/obuchenie-v-gruzii/` dropped `63` → `0` clicks because it redirects to `/ru/uslugi/vnzh-v-gruzii/` (`Page with redirect`) while still listed in `sitemap.xml?lang=ru`.
  - `/ru/uslugi/registracziya-biznesa-v-gruzii__trashed/` still logged `2` impressions in Oct–Nov.

## 3. Why organic leads fell in Sep while GSC clicks halved in May (Open item 5)

*Sources: GSC `https://pbservices.ge/` and Monday `monday_export_2026-11-21.csv` via `monday_leads.py` (Google organic web form leads, `2026-03-01`–`2026-11-20`; Nov is 20 days).*

| Month | Blog clicks (GSC) | RU `/uslugi/` clicks | RU `/uslugi/` leads | EN `/services/` clicks | EN `/services/` leads | Total Google organic leads |
|---|---:|---:|---:|---:|---:|---:|
| Mar 2026 | 11,802 | 838 | 37 | 221 | 76 | 144 |
| Apr 2026 | 12,632 | 766 | 30 | 147 | 72 | 143 |
| May 2026 | 8,306 | 513 | 27 | 113 | 75 | 158 |
| Jun 2026 | 4,962 | 421 | 21 | 91 | 65 | 121 |
| Jul 2026 | 4,914 | 483 | 23 | 124 | 91 | 170 |
| Aug 2026 | 4,660 | 354 | 14 | 155 | 66 | 126 |
| Sep 2026 | 3,964 | 273 | 18 | 70 | 53 | 113 |
| Oct 2026 | 3,871 | 173 | 15 | 89 | 36 | 88 |
| Nov 1–20 | 2,362 | 188 | 9 | 75 | 20 | 46 |
| **Apr → Oct %** | **−69.4%** | **−77.4%** | **−50.0%** | **−39.5%** | **−50.0%** | **−38.5%** |

- **May–Jun GSC drop was mostly low-converting blog traffic:** Blog clicks fell −60.7% (`12,632` → `4,962`), but blog pages only generated `10` organic leads in April (7.0% of total).
- **EN service pages masked the RU drop through August:** RU `/uslugi/` leads fell immediately from May (`37` Mar / `30` Apr → `27` May → `21` Jun → `14` Aug), but EN `/services/` clicks rebounded in Jul (`124`) and Aug (`155`) — matching a Keyword Planner spike in `bank account in georgia` (`210` Jun → `1,000` Jul → `1,300` Aug) — keeping EN service leads at `91` (Jul) and `66` (Aug).
- **Both languages declined together from September:** EN `/services/` clicks fell −54.8% in Sep (`155` → `70`) and EN service leads fell from `66` (Aug) to `36` (Oct, −45.5%), causing total Google organic leads to break down.
