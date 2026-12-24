# Semrush Setup & Reference (`pbservices.ge`)

**Last updated:** 2026-12-05

## Account & Plan

- **Plan:** Semrush One Pro+ (`$299/mo`, `1/1` user, `1,500` tracked keywords, `15` projects, `300,000` crawl pages, `1/1` AI Visibility Toolkit).
- **MCP / API policy:** Semrush MCP is intentionally removed from `~/code/automations/.mcp.json` (per-row API pricing wipes the `50,000` monthly quota in 2–3 calls). Use **free manual CSV exports** (`0` API units, up to `10,000` rows/export).
- **Single-source-of-truth rule:** GSC stays authoritative for `pbservices.ge` clicks, impressions, and CTR; Semrush is used for competitor Share of Voice, per-country ranks, AI Overviews, and AI citation tracking.
- **Drop-in CSV folder:** `~/Documents/Reports/pbservices.ge/semrush/<YYYY-MM-DD>/`

## 3-Project Architecture (`1,209 / 1,500` slots, GA4-Verified Countries)

Owner view: **Overall**, **English**, and **Russian** separately on Home. Top EN conversion countries (GA4): Georgia (`459`), South Africa (`129`), UAE (`50`), UK (`35`); RU: Georgia (`517`), Russia (`131`).

| Project | ID | Targets & Keyword Lists | Slots |
|---|---:|---|---:|
| **`PB Services - Overall`** | `16558567` | Georgia (`209` EN+RU), Russia (`100` RU), South Africa (`110` EN), UAE (`110` EN) + **sole Site Audit**, Backlink Audit, GA4, GSC | **529** |
| **`PB Services - EN`** | `32141981` | Georgia, South Africa, UAE, UK (`110` EN each, Mobile) + ChatGPT (`20`) & Gemini (`20`) | **480** |
| **`PB Services - RU`** | `32141891` | Russia, Georgia (`100` RU each) | **200** |
| **Total** | | | **1,209 / 1,500** |

- **Confirmed EN SERP competitors:** `ibccs.ge`, `legalese.ge`, `gegidze.com`, `expathub.ge`, `smallbusiness.ge`, `espero.ge` (ignore `aimers.io` and US State of Georgia `.gov` domains).
- **UI quirk:** Semrush hides the Language dropdown for `Georgia`; language switching appears only for officially multilingual countries (e.g. UAE).

## Current Archived Exports (Clean Baseline, `2026-12-04` – `2026-12-05`)

- **Position Tracking EN (`110` kws, Georgia, `Nov 28 – Dec 4`):** `~/Documents/Reports/pbservices.ge/semrush/2026-12-05/32141981_5881577_position_tracking_rankings_overview_20261205.csv`
- **AI Prompt Tracking (`20` EN prompts, `2026-12-05`):**
  - ChatGPT (`4 / 20` = `20.0%` cited): `~/Documents/Reports/pbservices.ge/semrush/2026-12-05/32141981_5930584_prompt_tracking_rankings_20261205.csv`
  - Gemini (`0 / 20` = `0.0%` cited): `~/Documents/Reports/pbservices.ge/semrush/2026-12-05/32141981_5930579_prompt_tracking_rankings_20261205.csv`
- **Keyword Gap (`953` rows, `2026-12-05`):** `~/Documents/Reports/pbservices.ge/semrush/2026-12-05/keyword_gap_all_20261205.csv`
- **Backlink Gap Matrix (`4,507` domains where PB = 0, `2026-12-05`):** `~/Documents/Reports/pbservices.ge/semrush/2026-12-05/pbservices.ge-backlinks_matrix.csv`
- **AI Cited Pages & US Competitor Prompt Gap (`2026-12-04`):**
  - `~/Documents/Reports/pbservices.ge/semrush/2026-12-04/ai_cited_pages_20261204.csv`
  - `~/Documents/Reports/pbservices.ge/semrush/2026-12-04/ai_competitor_prompts_20261204.csv`
- **Master Tagged Keyword Import CSVs (`2026-12-05`):** `semrush_import_en_110.csv`, `semrush_import_ru_100.csv`, `semrush_import_overall_209.csv` under `~/Documents/Reports/pbservices.ge/semrush/2026-12-05/`.

## Key Findings Logged in Strategy Sheet (`2026-12-05`)

- **Position Tracking EN (`110` kws):** `28` Top 3 · `20` Pos 4–10 · `7` Page 2 (11–20) · `55` >20/Not ranking.
  - **`M6` resolved (Bank Account AIOs):** `/services/bank-account-georgia/` ranks **`#1` inside Google AI Overviews** on `open a bank account in georgia` and `open bank account in georgia` (plus `#1` on `...remotely` variants). AIOs are active and absorbing clicks despite `#1` placement.
  - **Blog-over-Service cannibalization (`22` commercial terms, logged as `G08`):** `/blog/company-formation-georgia/` holds `#1`/`#2` AIO on `company formation in georgia` / `georgia company formation`; `/blog/individual-entrepreneur-registration-in-georgia/` holds `#1` AIO on `individual entrepreneur registration in georgia`; blog posts also rank instead of service pages on `bank of georgia registration` (`#8`), `open bank account georgia non resident` (`#9`), `solo bank` (`#10`), and `work permit in georgia country` (`#13`).
  - **1 slot cleanup pending:** Replace US-state keyword `register business with state of georgia` in the `110` EN list with `tax in georgia` (`590/mo`).
- **Google AI Mode Brand Performance (`2026-12-05` PDF, logged as `G01–G07`):**
  - `0.0%` non-branded brand SoV · `6` citations (`1.0%`) vs. real Tbilisi rivals `gegidze.com` (`24`, `4.1%`), `ge.andersen.com` (`19`, `3.2%`), `expathub.ge` (`17`, `2.9%`).
  - **Caveat:** Semrush's AI Mode prompt set is polluted by US State of Georgia `.gov` domains (`dor.georgia.gov`, `sos.ga.gov`, `dph.georgia.gov`), misclassifying the US "Georgia Tax Center" (`12.3%` SoV) as a competitor. Anchor `Tbilisi`, `Batumi`, `NBG`, `Georgian Revenue Service` early in EN copy.
  - **Actionable GEO gaps folded into `W1–W4`/`C2`/`P3`:** public "from X" pricing bands (`G01`, live `2026-12-17`), candid "Risks & Realities" blocks (`G02`), contextual cross-journey links on cited blogs (`G03`), neutral "Expert Guide" framing (`G04`), archetype-specific review snippets (`G05`, open), HR/EOR hiring comparisons (`G06`, live `2026-12-18`). Parked in Backlog: "PB vs. Big Four / ExpatHub" & vertical hubs (`G07`; reject gated PDFs).
- **Keyword Gap (folded into `W1–W4`, `P2`):** `gegidze.com` leads Tax/TIN & Company (`tax in georgia` `#1`, `georgia tax id number` `#12`, `business setup in georgia` `#6`, `georgia company registration` `#6`, `virtual zone llc` `#4`); `expathub.ge` leads `business tax in georgia` (`#10` vs `#32`), `solo bank` (`#6` vs `#18`), `residence in georgia` (`#5`), and residency fee/10-day bank-certificate terms.
- **Backlink Gap (folded into `O1`):** Top `8` multi-rival referring domains where `pbservices.ge = 0`: `biznesebi.ge` (AS `14`, all 3 rivals), `forbes.ge` (AS `35`), `marketer.ge` (AS `33`), `taxravens.com` (AS `28`), `nomosgeorgia.com` (AS `21`), `tokenizer.estate` (AS `20`), `substack.com` (AS `88`), `luma.com` (AS `52`).
- **AI Prompt Tracking (`O2`, logged in `SEO KPIs`):** ChatGPT `20.0%` (`4/20`: `#1` Bank Account remotely, `#2` Buy real estate remotely, `#3` Tbilisi apartment prices, `#3` Close LLC/IE) vs. Gemini `0.0%` (`0/20`).

## 20 Baseline English Commercial Prompts (`O2`)

Tracked in `PB Services - EN` (`ChatGPT` & `Gemini`, US):
1. `How can a foreigner open a bank account in Georgia remotely?`
2. `Best Georgian banks for non-residents (TBC vs Bank of Georgia)`
3. `How to open a corporate bank account in Georgia for an LLC`
4. `What documents are needed to open a bank account in Tbilisi?`
5. `How to register an Individual Entrepreneur in Georgia with 1% tax`
6. `Georgia Small Business Status 1% tax requirements and limits`
7. `How to register an LLC in Georgia remotely as a foreigner`
8. `Cost and timeline to open a company in Georgia in 2026`
9. `Georgia IT Virtual Zone company tax benefits and requirements`
10. `International IT Company status in Georgia 5% tax rules`
11. `How to get a work permit in Georgia in 2026 for foreigners`
12. `How to get a residence permit in Georgia as an Individual Entrepreneur`
13. `How to get a residence permit in Georgia by buying real estate`
14. `How to become a tax resident of Georgia (183-day and HNWI rules)`
15. `How to get a VASP crypto license in Georgia from the National Bank of Georgia`
16. `Best legal and accounting firms in Tbilisi Georgia for expats`
17. `How to buy real estate in Tbilisi or Batumi remotely as a foreigner`
18. `Average apartment prices per square meter in Tbilisi Georgia`
19. `How to close an LLC or Individual Entrepreneur in Georgia`
20. `How to get married in Georgia as a foreigner`
