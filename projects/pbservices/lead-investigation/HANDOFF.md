# Handoff — `pbservices.ge` Lead Investigation

**Date:** `2026-12-01` | **Scope:** Ongoing lead-decline investigation for `pbservices.ge` (investigation & client follow-ups only — skill code refactors are separate).
**Primary Reference:** `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/BASELINE.2026-11-30.md`

---

## 0. Folder Contents (start here)
| File | Purpose |
|---|---|
| `HANDOFF.md` | This file — current verified ground truth, next steps, working rules |
| `SPECS.md` | Approved spec for the `lead-investigation` skill rebuild (5 batches; Batch 1 next) |
| `BASELINE.2026-11-30.md` | Frozen reference baseline (Jul–Nov 2026) and analytical standard |
| `monday_export_2026-11-21.csv` | Monday baseline CSV (skill `--baseline-csv` auto-discovery; `marketing-analysis` site config) |
| `2026-11-13_10-25-13_pbservices1254.xlsx`, `2026-11-13_14-28-33_pbservices1254.xlsx`, `2026-11-30_pbservices1254_nov.csv` | Yandex Direct exports (skill drop-in dir; `SPECS.md` §2.2 / §7 fixtures) |
| `trends_2026-11-30.json` | Google Trends snapshot (skill drop-in; refresh when `> 7` days old) |


---

## 1. Current Verified Ground Truth (`Jul – Nov 2026`, Cross-Checked Across 7 Sources)

Sources verified: **Monday.com** (board `18392721321`), **Respond.io API** (`RESPOND_IO_TOKEN` in `~/.config/automations/credentials.env`, space `449441`), **GA4** (`353738640`, `Asia/Tbilisi`), **GSC** (`https://pbservices.ge/`), **Google Ads** (`5963609731`), **Yandex Direct** (Nov 29 export), **Google Trends** (Nov 30 disambiguated snapshot), and **Website Analysis RUM** (`23–29 Nov`).

### A. Integrately Empty-PIN Bug Resolved (Explains ~Half of Apparent Monday Drop)
- **What happened:** On **Oct 23**, new PIN-based WA/TG tracking rolled out. Whenever a WhatsApp or Telegram chat arrived **without a PIN** (direct/off-site chats or deleted PIN), Integrately matched the empty `Reference ID` against existing empty-PIN rows and overwrote them instead of creating new Monday items.
- **Proof from Respond.io API:**
  - `WhatsApp` contacts (`Sep 22–Oct 22` → `Oct 23–Nov 23`): **`220 → 218` (`-0.9%` — completely flat)**.
  - `Telegram` contacts: **`28 → 115`** (recovered from a late-Sep outage).
  - **Missing from Monday (`Oct 22 – Dec 1`):** **`173` total** — **`119` WhatsApp** (`116` No PIN, `3` Has PIN; `88` in `Nov 1–29` = `+21.2/wk`) + **`54` Telegram** (`54/54` No PIN; `38` in `Nov 1–29` = `+9.2/wk`).
- **Status (COMPLETED `2026-12-01`):**
  - Integrately empty-PIN exception verified live on Monday (`13681906538` WA + `13681881389` TG created cleanly on `2026-12-01`).
  - **Monday backfill completed & verified live** on board `18392721321` (`Current Clients 2026`, `Channel of Aquisition = Backlog`): **`160` clean items** (`116` WA + `44` TG; `40` in Oct + `120` in Nov; `2` test run + `158` batch; `0` duplicate phones/emails). **`13` rows excluded** (`9` already in Monday + `4` obvious spam / Instagram OTP). Receipt: `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/backfill_receipt_20261201.csv`.
  - **Clobbered row cleaned:** Monday item `13124273767` (`Max iSF (copy)`) stripped of the prepended `Follow-up from Webform` overwrites and restored to its original `TAO SUN` / `Telegram` / IE & Work Permit inquiry.
  - Source CSVs retained at:
    - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/missing_monday_whatsapp_20261201.csv` (`119` rows)
    - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/missing_monday_telegram_20261201.csv` (`54` rows)

### B. True Business Lead Reality (After Accounting for the `+30.4/wk` Nov Sync Gap)
- **Raw Monday (before backfill):** `Jul 180.4/wk` (`25.8/d`) → `Aug 186.5/wk` (`26.6/d`) → `Sep 196.0/wk` (`28.0/d`, peak wk `W38` `32.3/d`) → `Oct 156.0/wk` (`22.3/d`) → `Nov 129.4/wk` (`18.5/d`, `-34.0%` vs. Sep / `-30.6%` vs. Aug).
- **True Nov volume (backfilled):** `129.4 + 30.4` = **`~159.8/wk` (`~22.8/d`)** *(or `~155/wk` / `~22/d` after ~10–15% spam review)*.
  - **True `Sep → Nov` drop:** **`~-18.5%` to `-21%`** (not `-34%`).
  - **True `Aug → Nov` drop:** **`~-14.3%` to `-17%`** (not `-30.6%`).

### C. True Drivers of the Remaining Real Drop (`Sep → Nov`, Gross Real Drop = `-44/wk`)
1. **Google Organic / SEO — down `~38–45%` (`-16.8/wk`, `~38%` of real gross drop, #1 real loss):**
   - **Wave 1 (`Sep → early Nov`, pre-Nov 10):** `-30%` Organic leads (`43 → 30/wk`), following Google's Sep 24–Oct 8 Spam Update (`W39` `-20.4%` imp) and cooling demand.
   - **Wave 2 — Direct Hit by Google's November 2026 Core Update (`Nov 10 – Nov 24`):** exact timing match — GSC flat for 7 weeks (`W39–W45`, `67k–71k` imp, AvgPos `8.2–8.7`), then collapsed in `W45 → W48` (`1,337 → 561` clicks **`-58.0%`**, AvgPos `8.51 → 13.81`).
   - **`2 × 2` YMYL vs. Non-YMYL proof (`W45 → W48`):** across `45` YMYL legal/banking/tax pages (`34` RU + `11` EN), clicks fell **`~2×` harder** (`-78%` RU, `-68%` EN) than lifestyle posts (`-52%` RU, `-31%` EN). Directly corroborated by Francesco's **28-page audit confirming `326` factual inaccuracies** (all `326` YMYL fixes have just been rolled out; Google pre-announced a **December 2026 Core Update**).
   - **Brand vs. Non-Brand:** Brand clicks held steady (`Aug 42 → Nov 50/wk`, `+19%`); entire SEO loss is non-brand discovery.
2. **Yandex Ads — down `~44–48%` (`-12.1/wk`, `~28%` of real gross drop, #2 real loss) [AUDITED `2026-12-01`]:**
   - **Two earlier assumptions disproved:** Campaign `118620449` (`pbservices.ge от 14.03.25`, Campaign Wizard / pay-per-conversion) did **not** go inactive in Nov (GA4 logs `W44: 86`, `W45: 112`, `W46: 87`, `W47: 54`, `W48: 58` sessions; omitted from Nov 30 CSV only because Campaign Wizard is exported separately). And `0` conversions in `2026-11-30_pbservices1254_nov.csv` is a Report Wizard **export artifact** (no Metrika goal selected) — `2026-11-13_10-25-13_pbservices1254.xlsx` proves **`36` conversions on Nov 1–12** (`15` in `118290239`, `21` in `711062809`) plus **`9`** in `118620449` (`Nov 1–11`).
   - **Real root cause:** `118620449` fell **`-87.8%` Sep → Nov** (`643.3 → 78.2/wk`; Webforms `7.0 → 2.1/wk` `-70.0%`, WA `11.9 → 1.4/wk` `-88.2%`, TG `8.2 → 0.5/wk` `-94.2%`, engagement `27.0% → 50.1%`), cliffing in **W40 (early Oct)** when four countries that produced **90%+ of its Sep conversions** vanished across `yandex/cpc`: **Azerbaijan** (`-97.6%`), **Iran** (`-99.0%`), **Kazakhstan** (`-89.2%`), **France** (`-95.5%`), while Georgia (`+25.6%`), Russia (`+21.8%`), and Belarus (`+35.8%`) all grew. UI check still needed: confirm whether those 4 geos were intentionally excluded around Oct 1 and re-export Nov 1–30 with Metrika goal selected.
3. **External Search Demand — down `~20–35%` (cross-channel macro driver):**
   - Unbiased exhaustive GSC sign test (`pos ≤ 10`, `AugImp ≥ 10/wk`, flat/improved rank, `n = 66`): **`48` down vs. `18` up (`72.7%` declined, `p < 0.0003`)**; 15 stable-rank commercial queries `-37.3%` Aug→Nov.
   - Weekly continuous core Google Ads eligible searches fell steadily through Nov: `W38 19,256 → W48 12,009` (`-37.6%`). Monthly total looked flat (`-1.0%` Aug→Nov) only because `work permit | ru` surged **`+123.7%`**, masking `-79.1%` in `Georgia RU`.
4. **Direct & Other Referrals — `-9.6/wk` (`~22%` of real gross drop — downstream effect):**
   - GA4 Direct sessions stayed flat (`-0.3%` Sep→Nov); volume tracks overall discovery visibility.
5. **Google Ads — `-4.4/wk` (`~10%` of real gross drop; healthiest channel, still `+12–19%` vs. Aug) [AUDITED `2026-12-01`]:**
   - Clean EN Paid CVR `11.6%` and WA+TG rate `3.10%` after stripping **`777` spoofed Thailand/Georgia `google / cpc` sessions** (`€0` spend in Ads) hitting `/services/crypto-license-georgia` in Nov.
   - **`/services/bank-account-georgia/` (`-18.2` raw conv Oct → Nov) solved:** Not a landing-page bug (`Europe+Asia+Middle East` held `13.2%` CVR on the exact same URL). `Georgia EN | Bank Account` reverted from an Oct CVR spike (`12.9%` → `8.8%`, back to Sep's `8.5%`), with **70% of the loss (`-12.7` conv)** on one broad navigational term: **`"bank of georgia"`** (`19.7 → 7.0` conv). Add negatives for off-target bank queries (`chase bank`, `luma capital one`, `basis bank`, `liberty bank registration`).
   - **Budget reallocation opportunity (account-budget neutral):** **`work permit | en`** is hard budget-capped (**`33.9%` Budget Lost IS** on `€10/d`, `8.8%` CVR, `€22.7` CPA → raise to `€16–18/d` for `+1.5–2.3` conv/wk) and **`Georgia EN | new`** is budget-capped (**`18.8%` Budget Lost IS** on `€30/d`, `€18.7` CPA, `+77%` demand vs. Aug → raise to `€38/d`), funded from idle caps (`Georgia RU` spends `€6.2/d` of `€30/d`, `wedding | en` `€6.0/d` of `€20/d`, `CIS` `€3.2/d` of `€15/d`). Do **not** raise **`work permit | ru`** budget (`0.0%` Budget Lost IS, `41.9%` Rank Lost IS, `3.9%` CVR, `€26.0` CPA) until CVR/search terms/RU landing page are fixed.

### D. Ruled Out / Separate Outliers
- **Website forms & tracked CTAs:** working normally (`72.6%` RUM completion, `0` send errors; `Tracked WA ÷ GA4 WA` flat at `50.3%`–`52.0%`). Raw GA4 `FRL_submit_popup` `-43.4%` was repeat events in Sep–Oct (`1.73–1.79` events/user); unique popup users were `+3.1%/wk` vs. Aug. Minor friction only: `/ru/` Name-field validation (`7/11 = 64%`) and `#24 WS Form config 401` (`23` hits).
- **Separate missed opportunity (not a drop driver):** `46.3%` of Russia visits fail to finish loading (Cloudflare throttling → Beget move in progress, `~2 leads/wk` at risk) and `11.0%` of Paid visits miss edge cache (`~3 leads/wk` at risk).

---

## 2. Key Files & Cached Snapshots
- **Frozen Baseline:** `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/BASELINE.2026-11-30.md`
- **Latest 1-Page Brief (MD + PDF):**
  - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/MD/lead_brief_20261130.md`
  - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/PDF/lead_brief_20261130.pdf`
- **Cached Raw API Snapshots (through `2026-11-29`):** `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/runs/20261130T033508Z/raw/`
- **Credentials:** `MONDAY_TOKEN` + `RESPOND_IO_TOKEN` in `~/.config/automations/credentials.env`; GA4/GSC/Ads/Kinsta via `~/code/automations/.agents/skills/data-engine/scripts/mcp_client.py` (`~/code/automations/.venv/bin/python`).

---

## 3. Immediate Next Steps for the Investigation Session
1. ~~**Verify Monday backfill & Integrately fix:**~~ **DONE (`2026-12-01`)** — Integrately fix verified (`13681906538`/`13681881389`), **`160` clean items** (`2` test + `158` batch; `116` WA + `44` TG; `13` dupes/spam excluded) backfilled with `Channel of Aquisition = Backlog`, and clobbered row `13124273767` (`Max iSF (copy)`) restored.
2. **Yandex Direct UI check (`#2` real driver — data audit DONE `2026-12-01`):** confirm with PPC manager whether Azerbaijan/Iran/Kazakhstan/France were intentionally excluded from `118620449` around Oct 1, and re-export Nov 1–30 with Metrika goal selected to verify Nov 14–29 conversion logging.
3. **SEO / Dec 2026 Core Update tracking (`#1` real driver):** latest GSC day verified as `2026-11-29` (W48 end; Nov 29 avg pos `19.0`); monitor `W49+` GSC recovery (~Dec 4–5 earliest clean read) after the `326` YMYL fixes and track Google's pre-announced December Core Update.
4. **Google Ads execution (audit DONE `2026-12-01`):** apply budget-neutral cap increases (`work permit | en` `€10 → €16–18/d`, `Georgia EN` `€30 → €38/d` from idle `Georgia RU` / `wedding | en` / `CIS` caps), add bank-account negatives, and audit `work permit | ru` search terms & RU landing page (`3.9%` CVR).
5. **Regenerate updated client report** once early-December data (`W49`, ~Dec 4–5) lands (Monday backfill is complete; skill rebuild spec approved at `SPECS.md`).
6. **Post-backfill draft (`2026-12-02`):** `runs/20261202T054030Z` (window `Jul 1 – Nov 29`; Monday re-pulled `2026-12-02` with `pull_monday`'s query via the monday.com connector sandbox; other sources from `20261201T083207Z`). Nov: all leads `162.4/wk` (`-20.5%` vs. Sep, `-13.0%` vs. Aug, `-10.1%` vs. Mar–Aug mean `180.6`), webforms `88.6/wk` (`-1.2%` vs. Mar–Aug `89.6`), non-webform `73.9/wk` (`-18.9%`). Respond.io ↔ Monday `1–29 Nov` on real keys (PIN, phone incl. digits in item name, Telegram `@username` from Respond.io field `telegram`, receipt, exact name ±1 day): `307/313` matched, `6` unmatched (all no PIN). Monday has `160` `Backlog` items; the receipt lists `156`. Monday stores PINs without the `PIN-` prefix and cannot hold the Respond.io contact id (owner, `2026-12-02`). Draft MD only, no PDF (Spec D not run).
7. **Batch 1 landed (`2026-12-02`, uncommitted):** keyed reconciliation, Search Console lag/truncation, Yandex loader, incidents + backfill lens. Draft run `runs/20261202T061758Z`: Nov `162.2/wk` (`-20.6%` vs. Sep; staff row excluded), CRM gap `6` contacts (upper bound `+0.9%`), Search Console `TRUNCATED` (run with `--allow-partial`). Before the next live run on the host, pull the new files listed in `scripts/tests/fixtures/run_20261130/MANIFEST.json`.
8. **Batch 1 committed and live-verified (`2026-12-02`):** commits `848e7ed` + `3959a06` (not pushed). Live run `runs/20261202T075900Z` (all sources live, direct connectors): Nov `162.2/wk` (`-20.6%` vs. Sep) unchanged; CRM gap now `4` contacts (`310/314` matched, all `4` no PIN, upper bound `+0.6%`). Verified live: Ads budgets (`work permit | en` €10/d, `Georgia EN` €30/d), PIN cache (`266` reused + `218` checked), GA4 campaign × country (not truncated), GSC at `rowLimit 25,000` complete (`7,850–11,562` query rows/month, no date split needed, so the split path is still unit-tested only). Fixed: Ads change history window (30 days from today). Search terms: the spec's `500`/month cap was cutting the zero-conversion tail (7–17% of clicks), so it now pulls every term (`limit 10,000`; 548–611/month) and records coverage per month; only ~50% of campaign clicks/conversions are visible (Google hides low-volume terms). Clean run `runs/20261202T082706Z`: **all 9 sources `OK`, gate passes without `--allow-partial`**, numbers unchanged (`162.2/wk`, `-20.6%`, CRM gap `4`, `+0.6%`). The two 30 Nov Telegram contacts with PINs (`R95MTRZC`, `OYYSC81W`) are now in Monday. Connector fix: `.mcp.json` had been hand-edited to route `kinsta`/`search-console` through `~/.dsh/connectors`, which broke after the repo move; regenerated from the template (`node tools/render-mcp-config.mjs`), `FACTS.md` updated.
9. **Batch 2 (probes) committed (`2026-12-02`):** `83c5aa3` (2a: contribution tree, daily pattern, CRM sync, demand, SEO inflection), `c42bf4b` (2b: paid search, search terms, six opportunity screens), `a9841d4` (2c: explained share + `must_explain`), not pushed; `check.sh --changed` ALL GREEN at each commit (36 probe tests, incl. frozen-run replay). Live-raw replay `runs/20261202T085752Z` (raw of `20261202T082706Z`, all 9 sources `OK`, gate passes without `--allow-partial`): headline unchanged (`162.2/wk`, `-20.6%`); **explained share `80.5%`** of the `-42.0/wk` gross drop (Organic, Yandex Ads, Google Ads explained; `Other / Manual -5.9` and `Yandex Organic -2.3` not) → queue `OPP-01..03` + `RESIDUAL-01`. Probe results: Yandex `118620449` geo cliff (AZ/IR/KZ/FR, `needs_ui_check`) with "campaign inactive" and "conversion tracking broken" disproved; `"bank of georgia"` = `66%` of the `/services/bank-account-georgia/` loss Oct → Nov (`FACT`, coverage `60.7% / 53.0%`); capped `work permit | en` + `Georgia EN`, idle `Georgia RU` / `wedding | en` / `CIS`; `work permit | ru` rank/CVR-constrained; striking distance suppressed (two Ranking incidents). **New:** organic leads `44.6/wk` (Sep) → `28.4` (1 Oct – 9 Nov) → `27.3` (from 10 Nov): the November core update owns only `-1.1/wk` so far; most of the organic lead loss is Wave 1. Open interpretation calls for the owner: see `SPECS.md` §9 (2 Dec, Batch 2).

10. **Batch 3 (trend mode + organic funnel) committed & live-verified (`2026-12-02`):** commits `e8dd3a6` (pinned reference defaults), `8c3cde2` (3a: reference baseline, relabel detector AU10/AU11, trend window, SIGNAL + EWMA, run-over-run), `8ca4e09` (3b: 7 new GSC/GA4 pulls, `query_taxonomy.json` / `page_groups.json` / `topic_map.json`, `AI Assistant` channel, phone-prefix country A5), `07c6ace` (3c: exact LMDI bridge, Layers 1/2/3/5), `1fb1800` (3d: four GSC query views, quick-win subtypes + suppression, calibration, Layer 4 AI search), `30994c9` (live-verification fixes), not pushed; `check.sh --changed` ALL GREEN across all 8 test suites. Verified live (`runs/20261202T110035Z` → `runs/20261202T110259Z`, all 9 sources `OK`, C1–C10 passed without `--allow-partial`): headline vs Mar–Aug reference `180.7 → 162.2/wk` (`-10.2%`, opens investigation, inside ±10.7% weekly noise band); attribution base Aug → Nov (`all_normal_to_curr`, `-13.1%`); Layer 1 demand `down` (`FACT`, median `-19.8%` `ESTIMATE`); Layer 5 `ALL:all|Webform` LMDI (`28.23 → 15.21`, `-13.02/wk`, `100.1%` sum) attributes `+52.5%` to Visibility (`-6.83`) and `+35.7%` to Demand (`-4.64`), Landing `-6.4%` and Action `-6.6%` clean; AI Assistant `7.0 → 7.0/wk` (does not compensate, ratio `0.0`, page overlap `35.3%`); query views exclude brand/3rd-party nav and suppress subtypes 2–3 during the Dec core update. Batch 4 (Stage 2 + C11 gate + publishing integrity) next.

11. **Batch 4 (Stage 2 + C11 gate + publishing integrity) committed (`2026-12-02`):** `e4be708` (4a: `findings.py` `findings.json` + tamper-evident receipts, `--findings` flag, AU12 draft isolation inside `runs/<ts>/`, AU13 JSON-only dual-hash adversarial stamp, AU14 "Mis-tagged" wording + run-id/hash footers), `d9aa72c` (4b: findings-driven rendering with tier qualifiers, `render_map.json` exact 1-based physical line spans, Brief layout by data §5.5, Full Report new sections), `3a2051d` (4c: C11a–l fail-closed gate — warns on `--draft`, blocks non-zero on publish — with 13 fail-closed negative tests in `test_c11_gate.py`), not pushed; `check.sh --scope lead-investigation` ALL GREEN across all 10 test suites. Live-raw draft replay `runs/20261202T115918Z` (from `20261202T110035Z/raw`, all 9 sources `OK`) verified `MD/` untouched, `findings.json` + `render_map.json` written, and zero C11a/d/e/f/g/h/i/j/k/l warnings (only the 4 expected C11b `must_explain` items awaiting Stage 2). **Batch 5 (`SKILL.md` + Stress Tests A & B + Brief 1/1 A4)** is the final batch.

12. **Batch 5 (workflow + acceptance) committed (`2026-12-02`):** commit `d0c30d9` (`SKILL.md` updated to v3 3-stage architecture + trend mode + Stage 2 ladder/stop rule/receipts + dual-hash Spec D; `expected_findings_20261130.json` + `test_stress_acceptance.py`). All acceptance gates pass (`bash check.sh --scope lead-investigation` ALL GREEN across all 11 test suites): **Test A** reproduces the Nov investigation + all 3 planned deviations, **Test B** (`--end 2026-09-30`) verifies growth mode (`+13.0%` vs reference, `investigation_open: false`, Brief led by `## Gains and Opportunities`, zero false CRM/SEO/paid drops), and frozen-run **Executive Brief exports cleanly at `1 / 1` A4** under strict Typst readability (Full Report also passes strict Typst at 7 pages). **All 5 rebuild batches (SPECS §8) are complete.** Ready for W49 live smoke run (~Dec 4–5, flagged as inside the December 2026 core update).

---

## 4. Non-Negotiable Working Rules for the Next Session
- **Plain English answer first, details after.** No diplomacy, no padding, no excuses.
- **Single denominator always:** never mix Webforms-only shares with an All-Leads headline; every reconciliation table must sum to `100.0%`.
- **Never bundle `WA + TG` or `google/cpc + yandex/cpc`**, never average a falling month into a baseline, always normalise monthly counts to `/wk`, and always check `eventCount ÷ totalUsers` + `Respond.io ↔ Monday` sync before diagnosing lead drops.
