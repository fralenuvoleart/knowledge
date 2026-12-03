# PB Services — Lead Decline Baseline & Analytical Standard (Updated 1 Dec 2026)

Frozen, internally audited reference baseline (`2026-07-01` to `2026-11-29`, with `Jan–Jun` context and `Dec 1` Respond.io reconciliation) cross-verified across **7 primary sources**: Monday.com, Respond.io API, GA4 (`353738640`), GSC, Google Ads (`5963609731`), Yandex Direct, and Website Analysis RUM (`23–29 Nov`).

## 0. Critical Dec 1 Resolution — Integrately Empty-PIN Bug Explains ~Half the Apparent Drop

**Direct Respond.io API reconciliation (`Oct 22 – Dec 1`) proved that WhatsApp & Telegram leads did NOT drop — an Integrately automation bug silently dropped `173` no-PIN leads from Monday starting Oct 23** (when `Reference ID` was empty, Integrately matched and overwrote existing empty-PIN rows instead of creating new items):
- **Respond.io WhatsApp (`Sep 22–Oct 22` vs. `Oct 23–Nov 23`):** `220 → 218` (**`-0.9%` — completely flat**), while Monday dropped `214 → 105` (`-51%`).
- **Exact missing leads (`Oct 22 – Dec 1`):** **`173` total** — **`119` WhatsApp** (`116` No PIN, `3` Has PIN; `88` in `Nov 1–29` = `+21.2/wk`) + **`54` Telegram** (`54/54` No PIN; `38` in `Nov 1–29` = `+9.2/wk`).
- **Backfill CSVs exported:**
  - `~/Documents/Reports/pbservices.ge/lead-investigation/missing_monday_whatsapp_20261201.csv` (`119` rows)
  - `~/Documents/Reports/pbservices.ge/lead-investigation/missing_monday_telegram_20261201.csv` (`54` rows)
- **Impact on headline reality (`Nov 1–29`):** Backfilling the `126` missing Nov leads (`+30.4/wk`) lifts true Nov volume from `129.4/wk` (`18.5/d`) to **`~159.8/wk` (`~22.8/d`)** *(or `~155/wk` / `~22/d` after trimming ~10–15% spam/non-leads)*.
  - **True `Sep → Nov` business drop:** **`~-18.5%` to `-21%`** *(not `-34.0%` — `30.4` of `66.6/wk` was the Integrately bug)*.
  - **True `Aug → Nov` business drop:** **`~-14.3%` to `-17%`** *(not `-30.6%`)*.
  - **True drivers of the remaining real drop (`-44/wk` gross across Webforms + Tracked channels):** **#1 Google Organic / SEO (`-16.8/wk`, ~38% of real gross drop)**, **#2 Yandex Ads (`-12.1/wk`, ~28%)**, **#3 Direct/Other (`-9.6/wk`, ~22%, downstream)**, **#4 Google Ads (`-4.4/wk`, ~10% vs. Sep peak, still `+12–19%` vs. Aug)**.

## 1. Raw Monday.com Baseline (`Jul → Nov` 2026 — Before Backfill, All Rates Normalised `/wk`)

*Note: Raw Monday `Oct 23 – Nov 29` numbers below are understated by `~30.4/wk` (`+21.2/wk` WA, `+9.2/wk` TG) due to the Integrately empty-PIN overwrite bug documented in Section 0.*

| Metric (per week) | Jul (31d) | Aug (31d) | Sep (30d, peak) | Oct (31d) | Nov (29d) | Aug → Nov | Sep → Nov |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Monday All Real Leads / wk** | 180.4 *(25.8/d)* | **186.5** *(26.6/d)* | **196.0** *(28.0/d)* | 156.0 *(22.3/d)* | **129.4** *(18.5/d)* | **-30.6%** | **-34.0%** |
| **Monday Webforms / wk** | 92.1 | 98.9 | 121.8 | 104.5 | **83.5** | **-15.6%** | **-31.4%** |
| **Monday Total WA + TG / wk** | 20.8* | **66.8** | **69.5** | 46.5 | **42.2** | **-36.8%** | **-39.3%** |
| **GA4 WA + TG clicks / wk** | 131.4 | 115.6 | 112.2 | 74.7 | **75.6** | **-34.7%** | **-32.7%** |
| **GA4 `Contact_views` / wk** | 75.2 | 84.9 | 96.6 | 79.9 | **59.4** | **-30.1%** | **-38.5%** |
| **GA4 `FRL_click_CTA_all` / wk** | 110.0 | 112.0 | 103.4 | 86.0 | **80.1** | **-28.5%** | **-22.5%** |
| **GA4 `FRL_submit_popup` (unique users / wk)** | — | 19.2 | 23.3 | 22.1 | **19.8** | **+3.1%** | **-15.0%** |
| **GA4 `FRL_submit_service` (events / wk)** | 57.4 | 58.3 | 59.3 | 64.4 | **59.4** | **+1.9%** | **+0.2%** |
| **GA4 `FRL_submit_conversions` (unique users / wk)** | — | 80.4 | 82.6 | 89.6 | **78.2** | **-2.7%** | **-5.3%** |
| **GA4 Clean Sessions / wk** *(excl. 777 Nov junk)* | 5,322 | 4,347 | 4,357 | 4,077 | **3,416** | **-21.4%** | **-21.6%** |

*\*Jul WA/TG in Monday is partial (`20.8/wk`; `Other/Manual` was `67.5/wk` before mid-July sync launch). Raw Nov GA4 sessions = `14,929` (`3,604/wk`); clean Nov sessions = `14,152` (`3,416/wk`) after stripping `777` spoofed Thailand/Georgia `google / cpc` sessions to `/services/crypto-license-georgia`. Historical All Real Leads: Apr `26.7/d`, May `24.1/d`, Jun `24.4/d`, Jul `25.8/d`, Aug `26.6/d`, Sep `28.0/d` (peak wk `14–20 Sep` = `32.3/d`), Oct `22.3/d`, Nov `18.5/d`, Last 14d `16–29 Nov` = `17.5/d`.*

### Weekly Trajectory (`W44–W48`, Oct 26 – Nov 29)

| Week | Dates | All Leads | Leads/d | Webforms | WA+TG | vs. Aug (`26.6/d`) | vs. Sep (`28.0/d`) | vs. Peak Wk (`32.3/d`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **W44** | Oct 26–Nov 1 | 118 | 16.9 | 86 | 25 | -36.6% | -39.8% | **-47.8%** |
| **W45** | Nov 2–8 | 145 | 20.7 | 86 | 54 | -22.1% | -26.0% | -35.9% |
| **W46** | Nov 9–15 | 127 | 18.1 | 93 | 31 | -31.8% | -35.2% | **-43.8%** |
| **W47** | Nov 16–22 | 117 | 16.7 | 74 | 40 | -37.2% | **-40.3%** | **-48.3%** |
| **W48** | Nov 23–29 | 128 | 18.3 | 73 | 48 | -31.3% | -34.7% | **-43.4%** |

*Last 14d (`W47–W48`): `17.5/d` (`-37.5%` vs. Sep avg, `-45.8%` vs. peak week `W38`), with Webforms down to `73–74/wk` (`-40%` vs. Sep).*

---

## 2. Demand vs. SEO/Visibility Cross-Check (`Jul → Nov`)

Google Ads Eligible Searches (`impressions / search_impression_share` — real-time auction volume adjusted for our own IS) cross-checked against GSC and Google Trends:

| Metric (per week) | Jul | Aug | Sep | Oct | Nov | Aug → Nov | Sep → Nov |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Ads Eligible Searches (Total)** | 19,737 | 15,620 | 19,531 | 17,898 | **15,462** | **-1.0%** | **-20.8%** |
| ↳ EN Eligible Searches | 12,058 | 8,773 | 12,138 | 10,566 | **10,543** | **+20.2%** | **-13.1%** |
| ↳ RU Eligible Searches* | 7,679 | 6,847 | 7,393 | 7,331 | **4,920** | **-28.1%** | **-33.5%** |
| **GSC Total Impressions** | 117,500 | 102,581 | 85,360 | 72,740 | **55,965** | **-45.4%** | **-34.4%** |
| **GSC Total Clicks** | 1,419 | 1,368 | 1,210 | 1,126 | **955** | **-30.2%** | **-21.1%** |
| **GSC Avg Position** | 8.62 | 9.62 | 8.27 | 8.62 | **10.00** | **-0.38** | **-1.73** |
| **GSC Brand Clicks** | 42 | 42 | 63 | 44 | **50** | **+19.0%** | **-20.6%** |

*\*RU Eligible Searches in Nov are partly depressed by pausing `wedding | ru` on Nov 10. Google Trends EN clean terms drop near `0` due to niche clipping (Ads proves `10,543/wk` EN searches occurred in Nov); RU Trends (`внж грузии` `-26.4%`, `ип в грузии` `-5.5%`) aligns with softer Nov RU demand.*

**Verdict on Demand vs. Rank (Unbiased Exhaustive GSC Partition + Ads Weekly + Trends):**
- **Both external demand contraction AND ranking loss are real and roughly comparable:**
  1. **External demand contraction (`-16%` overall on stable-rank GSC; `-37%` on core commercial queries; still falling in late Nov):**
     - **Unbiased sign test** across *all* GSC queries (`pos ≤ 10`, `AugImp ≥ 10/wk`, rank flat or improved, `n = 66`, zero keyword filtering): **`48` down vs. `18` up (`72.7%` declined, `p < 0.0003`)**.
     - Across all `139` stable-rank queries (`-0.5 < Δpos ≤ +1.0`), impressions fell **`-15.6%`**; across `15` stable/improved-rank core commercial queries (banking, IE, residence permit), impressions fell **`-37.3%` Aug → Nov** (`-44.4%` Jul → Nov).
     - **Why monthly Ads Eligible Searches looked flat (`-1.0%` Aug → Nov):** `work permit | ru` surged **`+123.7%`** (`1,336 → 2,989/wk`), masking a **`-79.1%`** collapse in `Georgia RU` (`4,475 → 934/wk`) and `-22.6%` Sep→Nov in `Georgia EN`. Weekly continuous core Ads eligible searches fell every week in Nov: **`W38 19,256 → W45 16,193 → W46 15,360 → W47 14,670 → W48 12,009` (`-37.6%`)**.
     - All 7 Google Trends relocation/business terms fell (`внж грузии -44%`, `ип в грузии -42%`, `company registration georgia -70%`).
  2. **SEO ranking/visibility loss — Directly Hit by Google's November 2026 Core Update (`Nov 10 – Nov 24`):**
     - **Exact timing match (zero ambiguity):** GSC was flat for 7 straight weeks (`W39–W45`, `67k–71k` imp/wk, AvgPos `8.2–8.7`). The moment Google's **November 2026 Core Update** launched on **Nov 10** and finished on **Nov 24**, GSC collapsed: `W45` (`1,337` clicks, pos `8.51`) → `W46` (`966` clicks, pos `8.94`) → `W47` (`952` clicks, pos `10.24`) → **`W48` (`561` clicks `-58.0%`, `40,903` imp `-40.9%`, AvgPos `13.81` `-5.3` pos)**. *(Earlier `-20.4%` impression step-down in `W39`, Sep 21–27, also aligned with Google's **September 2026 Spam Update** `Sep 24 – Oct 8`.)*
     - **Synchronized sitewide hit across BOTH YMYL Services & Blogs (`W45 → W48`):** `RU Services` **`-71.8%`** clicks (pos `12.3 → 16.7`), `RU Blog` **`-67.1%`**, `EN Blog` **`-48.5%`** (pos `9.2 → 17.2`), `EN Services` **`-38.1%`** (pos `12.0 → 16.0`), `EN Home` **`-32.0%`** (pos `4.5 → 11.8`), `RU Home` (pos `3.3 → 7.8`). In the `Aug → Nov` exhaustive `2,000`-query partition, `213` rank-dropped queries lost `-46.1%` clicks and `470` Top-5 Aug queries disappeared from GSC's top-2,000.
     - **YMYL vs. Copy Quality `2 × 2` Test (`W45 → W48`, pages with `≥3` clicks in W45):** Identical gradient in both languages independently — **RU:** `Services (YMYL)` **`-86.2%`** (`n=8`) > `Blog YMYL` **`-76.1%`** (`n=26`, `16W/4B`) > `Blog Non-YMYL` **`-52.1%`** (`n=14`, `5W/1B`); **EN:** `Services (YMYL)` **`-88.9%`** (`n=1`) > `Blog YMYL` **`-67.7%`** (`n=11`, `8W/2B`) > `Blog Non-YMYL` **`-31.4%`** (`n=7`, `5W/0B`). **Verdict:** YMYL carries `+25` to `+35pp` heavier penalty (primary signal), layered on top of a `-31%` (EN) to `-52%` (RU) sitewide/copy-quality baseline.
     - **Organic Lead Impact Split (anti-confirmation-bias check):** Google Organic Monday leads fell in two waves — **Wave 1 (`Sep → W45`, pre-Core Update):** `43 → 30/wk` (`-30%`, `~15–20%` of total drop); **Wave 2 (`W45–46 → W47–48`, Nov 10–24 Core Update):** `33 → 23/wk` (`-30%`, `~12–15%` of total drop so far, with full lag still unfolding since rollout ended Nov 24).
     - **Honest boundary:** GSC proves a sitewide Core Update demotion weighted heavily toward YMYL, not *which* exact factual/editorial flaw triggered it — auditing the top-10 hit pages is needed ahead of Google's pre-announced **December 2026 Core Update**.

---

## 3. Clean Channel Attribution (Separating Real Drops from Oct 23 Reclassification)

Because `341` of `342` `Untracked WA/TG` items sat in Monday `Direct / Untagged` until the **Oct 23 attribution fix** moved `~30/wk` into attributed channels, **Monday Webforms-Only** is the only distortion-free `Aug → Nov` channel benchmark:

| Channel | Clean Webforms/wk (`Aug → Nov`) | Clean Webforms/wk (`Sep → Nov`) | All Real Leads/wk (`Sep → Nov`*) | Verified Mechanism |
|---|---:|---:|---:|---|
| **Google Organic** | 28.2 → 15.4 (**-45.3%**) | 28.0 → 15.4 (**-44.8%**) | 44.1 → 27.3 (-38.1%) | Exact match to GA4 Organic Webforms (`-45.1%`) & GSC imp (`-45.4%`). Pure commercial rank loss; Brand clicks flat |
| **Yandex Ads** | 13.5 → 11.3 (**-16.3%**) | 21.9 → 11.3 (**-48.3%**) | 27.3 → 15.2 (-44.3%) | Campaign `118620449` dark; `yandex/cpc → /ru` WA+TG `-75.4%` (`118 → 29`); `0` Yandex conversions logged in Nov; RUM `46.3%` RU unfinished loads |
| **Google Ads** | 33.4 → 39.8 (**+19.2%**) | 44.8 → 39.8 (**-11.1%**) | 54.4 → 50.2 (-7.7%) | Healthy vs. summer via higher IS (`46.5%` Nov, `51.2%` late Nov); clean EN CVR `11.6%`, WA+TG rate `3.10%`. Drags: `/services/bank-account-georgia/` (`-16` conv), `wedding · ru` paused 10 Nov |
| **Direct / Untagged** | 12.9 → 9.9 (**-23.1%**) | 14.0 → 9.9 (**-29.3%**) | 49.5 → 23.2 (-53.2%*) | *All-Leads `-53.2%` is inflated by Oct 23 moving `~22/wk` of Untracked WA/TG into attributed channels; true Direct drop is `-23%` to `-29%` |
| **Other / Manual** | 8.6 → 6.3 (**-26.9%**) | 12.1 → 6.3 (**-48.3%**) | 18.7 → 12.6 (-32.8%) | Secondary referrals / AI (`640` Apr → `207` Nov) / manual entries |
| **Yandex Organic** | 2.3 → 0.7 (**-67.9%**) | 0.9 → 0.7 (**-22.4%**) | 2.1 → 1.0 (-54.0%) | RU organic visibility loss + Russia Cloudflare throttling |

---

## 4. Deep-Dive Resolutions (All Previously Open Paradoxes Solved)

### A. WA/TG Drop (`-36.8%` Monday, `-34.7%/wk` GA4) — Traffic & Channel Mix, NOT Sync Cutoff or UX Bug
- **Oct 23 was an attribution fix:** `Tracked WA/TG ÷ GA4 clicks` jumped from `35.3%` (`W33–W43`) back to `51.8%` (`W44–W48`, W48 `59.7%`), while `Total WA/TG ÷ GA4 clicks` held steady (`61.8%` → `55.3%`, W48 **`62.3%`**). Rules out both a Monday sync cutoff and major messenger UX breakage.
- **Why WA/TG fell more than double Webforms (`Aug → Nov`):**
  - **54% of the sitewide WA/TG drop (`-108` clicks/mo) came from `yandex / cpc`:** In Aug, `yandex / cpc` converted **2.8× more on WA/TG than Webforms** (`152` vs. `55`), and RU Paid Search is **56% Telegram** (vs. EN Paid Search **83% WhatsApp**). **45% of the entire sitewide drop (`-89` clicks/mo)** came from ONE landing page — **`yandex / cpc` → `/ru`** (sessions `3,770 → 1,736` `-54.0%`, WA+TG `118 → 29` `-75.4%`, rate `3.1% → 1.7%`, Telegram `-80.7%` across Yandex, while Webforms on `/ru` rose `30 → 37`).
  - **32% (`-63` clicks/mo) came from `Organic Search`:** 100% consistent with Organic Webforms (`-41.7%` vs. `-45.1%`).
  - **`google / cpc` is clean:** `google / cpc [RU]` WA+TG rate held flat (`4.32% → 4.11%`). On `google / cpc [EN]`, **`777` spoofed/junk sessions** (`656` Thailand + `88` Georgia, `campaign=(referral)/(not set)`, `€0` spend in Google Ads `5963609731`) hit `/services/crypto-license-georgia` in Nov. Stripping them yields **`11.6%` Webform CVR** and **`3.10%` WA+TG rate** (flat vs. `3.07%` Oct, `3.02%` Sep).

### B. `FRL_submit_popup` `-43.4%` & `Monday ÷ GA4` Webform Flip — Solved (Repeat Events in Sep–Oct)
- Raw `FRL_submit_popup` events spiked in Sep–Oct (`Aug 99 → Sep 173 → Oct 175 → Nov 98`) solely because **`events/user` jumped from `1.16` (Aug) to `1.73` (Sep) and `1.79` (Oct), then returned to `1.20` (Nov)** — coinciding with a Georgia surge (`130 → 225 → 256 → 156`).
- **Unique users submitting `FRL_submit_popup` did NOT collapse:** `Aug 19.2/wk → Sep 23.3/wk → Oct 22.1/wk → Nov 19.8/wk` (`+3.1%` vs. Aug, `-15.0%` vs. Sep).
- Using **GA4 unique users** (`FRL_submit_conversions`) also eliminates the apparent Oct–Nov `Mon ÷ GA4` inversion: `Mon Webforms ÷ GA4 Unique Users` stayed **`> 1.0` in every month** (`Aug 1.23`, `Sep 1.47`, `Oct 1.17`, `Nov 1.07`).

### C. Website Analysis RUM (`23–29 Nov`, W48) — Forms Work, Two Real Infra/UX Leaks Confirmed
- **Forms are NOT broken:** `72.6%` completion (`82` of `113` starts, above `47.4%` benchmark), `0` send errors, `0` unknown outcomes; `/` `3 of 3` confirmed.
- **Confirmed leaks putting leads at risk right now:**
  1. **Russia connectivity (P0):** **`46.3%` of RU visits (`113/244`) did not finish loading** vs. `3.8%` rest of site (Cloudflare throttling in Russia; Beget migration in progress; `≥1–2` leads/wk at risk).
  2. **Paid edge-cache miss (P2):** **`11.0%` of Paid visits (`161/1,463`; Paid Desktop `17.0%`) did not finish loading** vs. `3.8%` Organic (`yclid`/`gclid`/`gbraid` bypass Cloudflare edge cache; `≈3` leads/wk at risk).
  3. **`/ru/` Name-field validation + WS Form 401:** `/ru/` had `4` of the `5` sitewide validation failures (`7/11 = 64%` confirmed, mostly Name field), and `#24 WS Form config 401` logged `23` hits on `/wp-json/ws-form/v1/form/12/full/`.

---

## 5. Complete Lessons Learned & Mandatory Metrics Checklist

### Analytical Failure Modes Caught & Banned
1. **Baseline dilution:** Never average a falling month (`Sep + Oct`) into the baseline. Always show **5 months (`T-4m → T0`)** with **Normal → Current** (`Aug → Nov`), **Peak → Current** (`Sep → Nov`), and **Last 14d**.
2. **Calendar-length bias:** Never mix `/wk` rates with raw monthly totals (`31d` vs. `29d` adds `-6.5%` fake drop). Normalise **every** monthly metric to `/wk` or `/d`.
3. **Unnormalised bucket cliffs & reclassification distortion:** Never cite `Untracked WA/TG` or `Direct` drops without checking `Total ÷ Upstream` (`Mon WA/TG ÷ GA4 clicks`) AND cross-checking against **clean Webforms-only** by channel.
4. **Raw eventCount vs. unique users:** Always check `eventCount ÷ totalUsers` on GA4 conversion events (`FRL_submit_popup` `1.79` events/user in Oct created a phantom `-43.4%` collapse and inverted `Mon ÷ GA4`).
5. **Channel-mix illusion (Paid Search bundling):** Never bundle `google / cpc` and `yandex / cpc`, or `EN` and `RU`.
6. **Unverified GA4 `cpc` pollution:** Always reconcile `GA4 google/cpc sessions` against `Google Ads clicks` and flag `(not set)/(referral)` campaigns with `€0` Ads spend (`777` junk Thailand/Georgia sessions).
7. **Monday `_lang` default bug:** Never derive `_lang` solely from `Page URL` (blank URLs defaulted `116` `RU` Untracked WA/TG items to `EN`); always fall back to Monday's `Language` column.
8. **Trends niche clipping:** Always triangulate Trends against **Google Ads Eligible Searches (`imp / IS`)** and **GSC Brand vs. Non-Brand**.
9. **Owner-reality & RUM triangulation:** Always sanity-check headline `%` against lived daily lead counts AND cross-check Website Analysis RUM (`unfinished loads`, `form starts → confirmations`, `validation errors`) before claiming or ruling out UX/infra causes.

---

## 6. Executive / WhatsApp Summary Gold Standard (Concise Plain-English Bar)

Reference example for short, business-owner-ready answers to analytical questions (separate from full Markdown/PDF reports). Rules: zero jargon, lead with lived `%` drop, highlight only each channel's `%` drop + share of total drop, explicitly state what is *not* broken, and end with 3 concrete next steps.

> **Cross-Channel Lead Analysis** (leads down **34%** since September, **>40%** in the last 3 weeks):
>
> Website forms and CTAs show no systemic conversion breakage (minor `/ru/` Name-field validation friction aside).
>
> **Main Causes by Impact** *(all shares anchored to Sep → Nov)*:
> • **Yandex Ads — down ~48% (~33% of total drop):** a main campaign went inactive in Nov *(cause to verify in Yandex Direct)* and conversion tracking logs 0 conversions.
> • **Earlier SEO erosion (Sep–early Nov) — down ~30% before Nov 10 (~15–20% of total drop):** commercial rankings slipped after Google's Sep 24 Spam Update and cooler demand. Brand clicks held (+19% vs. Aug) — the entire SEO loss (**~45%** Sep → Nov, ~33% of total drop combined) is non-brand discovery.
> • **Google Nov 2026 Core Update (Nov 10–24) — -58% Google clicks in 3 weeks (`W45 → W48`; ~12–15% of total drop so far, bigger risk ahead):** exact timing match — flat for 7 weeks until Nov 10, then sitewide drop across that exact 2-week rollout. Across 45 YMYL legal/banking/tax pages, clicks fell **~2× harder** (-68% EN, -78% RU) than lifestyle posts (-31% EN, -52% RU), backed by our **28-page audit (326 factual errors)** — pointing to **YMYL trust/factual quality** and a **weaker RU copy** baseline.
> • **External search demand — down ~20–35% (cross-channel driver):** core service searches (banking, IE, residence permits) fell since summer and kept sliding in late Nov (only work permits grew). Compounded SEO and explains most of Google Ads' **-11%** Sep → Nov dip *(~10% of total drop; still +19% vs. Aug)*.
> • **Direct & other referrals — down ~30–48% (~25% of total drop — downstream effect, not a standalone cause):** Direct sessions stayed flat (-0.3% Sep → Nov); leads here track overall demand and discovery visibility from SEO and paid channels.
>
> **Actions by Priority:**
> 1. **Yandex Ads recovery (fastest impact — ~33% of drop):** inspect/restore the inactive campaign in Yandex Direct, fix conversion tracking, and review `/ru/` traffic quality.
> 2. **SEO optimization (~33% of drop, urgent ahead of Google's pre-announced Dec Core Update):** with the 326 YMYL factual fixes now live, focus on E-E-A-T signals on service & blog pages and pruning thin RU posts *(GEO as secondary hygiene)*.
> 3. **Google Ads protection:** fix the drop on `/services/bank-account-georgia/`, shift budget toward growing verticals (work permits), and cut the 11% paid load failures (~3 leads/wk at risk).
> 4. **Separate missed opportunity (not a cause of the drop):** finish moving RU pages off Cloudflare (Beget) to recover ~2 leads/wk lost to Russia throttling (46% unfinished loads).
