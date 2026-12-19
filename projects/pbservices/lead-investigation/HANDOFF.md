# Canonical Source of Truth & Handoff — `pbservices.ge` Lead Investigation

**Last Reconciled:** `2026-12-14` | **Coverage:** `Mar 1 – Dec 14, 2026` (all old baselines & Nov/Dec contradictions merged and retired; supersedes `BASELINE.2026-11-30.md` and Nov 11–23 notes).

**Canonical Files & Snapshots:**
- **Latest Business-Owner Deliverable Report (MD + PDF):**
  - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/MD/lead_investigation_20261214.md`
  - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/PDF/lead_investigation_20261214.pdf`
- **v3 Automated Skill & Engineering Spec (`ALL GREEN`, 165 tests):**
  - Skill: `/home/francesco/code/automations/.agents/skills/lead-investigation/`
  - Spec: `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/SPECS.md`
- **Permanent Dec 12–14 Raw Audit Snapshots (`audit_20261214/`):**
  - `/home/francesco/Documents/Reports/pbservices.ge/lead-investigation/audit_20261214/` (`monday_aug_dec_full_with_flags_20261214.json`, `monday_merged_20261214.json`, `respond_io_merged_20261214.json`, `ga4_form_audit_20261214.json`, `wp_wsf_live_20261214.json`, `yandex_agency_report_20261119.xlsx`, `lost_lead_855_20261208.json`, plus Dec 12 GSC & Google Ads JSON pulls).
- **Pipeline Drop-in Directory Warning:** `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/` is `DEFAULT_DROPIN_DIR` in `run_audit.py` (auto-globs raw Yandex Direct Campaign/Report Wizard `.xlsx`/`.csv` and `trends_*.json`). Never place custom agency summary workbooks (such as `yandex_agency_report_20261119.xlsx`) inside this folder; keep them in `audit_<YYYYMMDD>/`.

---

## 1. Verified Historical & Current Lead Trajectory (`Mar – Dec 14, 2026`)

**Sources cross-verified:** Monday.com (`18392721321` + `activity_logs`), Respond.io API (space `449441`), GA4 (`353738640`, `Asia/Tbilisi`), GSC (`https://pbservices.ge/`), Google Ads API (`5963609731`) + Aimers Dashboard (`reports.aimers.io`), Yandex Direct Wizard exports + Agency Workbook (`Mar 2025 – Nov 19, 2026`), Google Trends, Live WordPress / WS Form DB (`wp_wsf_form`, `wp_wsf_submit`, `wp_wsf_form_stat`), Kinsta logs, and 33-day `fralenuvole` RUM beacon logs (`Nov 12 – Dec 14, 2026`).

### A. Full-Board Macro Context & Dec 1 Integrately Empty-PIN Backfill
- **Historical All-Leads Daily Pace (Monday Board `18392721321`):** `Apr: 26.7/d` | `May: 24.1/d` | `Jun: 24.4/d` | `Jul: 25.8/d` (`180.4/wk`) | `Aug: 26.6/d` (`186.5/wk`) | `Sep: 28.0/d` (`196.0–204.0/wk`, peak week `Sep 14–20 = 32.3/d`) | `Mar–Aug reference: 180.7/wk`.
- **Integrately Oct 23 – Nov 30 Empty-PIN Overwrite Bug (Fixed & Backfilled `2026-12-01`):**
  - From Oct 23 to Nov 30, when `Reference ID` (PIN) was empty on Respond.io WhatsApp/Telegram contacts, Integrately matched and overwrote existing empty-PIN Monday rows instead of creating new items.
  - On `2026-12-01`, **`160` clean items** (`Channel of Aquisition = Backlog`; `156` in `Oct 22–Nov 30`: `113` WA + `43` TG; `backfill_receipt_20261201.csv`) were backfilled to Monday, lifting November all-channel volume from `129.4/wk` raw (`-34.0%` vs Sep) to **`162.2/wk` (`~23.2/d`, `-20.6%` vs Sep `204/wk`, `-13.1%` vs Aug, `-10.2%` vs Mar–Aug `180.7/wk`)**.

### B. Clean Customer Webform Series (`Website CTA = Webform`, `date4`, Excl. `*@pbservices.ge`)

| Period | Days | Customer Webforms (`excl. @pbservices.ge`) | Daily Rate | Excluded `@pbservices.ge` Staff Proxy Forms | Key Milestone / Context |
|---|---:|---:|---:|---:|---|
| **Aug 2026** | 31 | 445 | **14.35/d** | 3 | Normal summer baseline (`98.9–100.5/wk`) |
| **Sep 2026** | 30 | 526 | **17.53/d** | 44 | Paid Ads + SEO peak (`121.8–122.7/wk`) |
| **Oct 1–19** | 19 | 322 | **16.95/d** | 62 | Respond.io TG offline `Oct 1–14` (`46` TG logged via `@pbservices.ge` form) |
| **Oct 20–21** | 2 | 40 | **20.00/d** | 2 | Last Monday UI phone-flag clicks (`Oct 20 06:11 UTC`); last office batch pastes |
| **Oct 22–28** | 7 | 64 | **9.14/d** | 1 | **`-51.5%` cliff** driven `66.2%` by **Oct 24–27 Google Ads spend blackout** |
| **Oct 29–31** | 3 | 48 | **16.00/d** | 0 | **`+75.1%` immediate rebound** (`22, 14, 12`) the day Google Ads resumed |
| **Nov 2026** | 30 | 369 | **12.30/d** | 21 | **Nov 10–24 Google Core Update** (`-58.0%` GSC clicks) + Yandex `-44.5%` clicks |
| **Dec 1–12** | 12 | 120 *(121 prior snap)* | **10.00/d** *(10.08/d)* | 12 | **Extra `-18.7%` drop** from **Dec 1–14 Google Ads `-32.6%` spend / `-30.7%` click drop** |
| **Aug 1 – Oct 21** | **82** | **1,333** | **16.26/d** | **111** | Full 82-day pre-drop customer baseline |
| **Oct 22 – Dec 12** | **52** | **601** *(602 snap)* | **11.56/d** *(11.58/d)* | **34** | **`-4.70/d` (`-28.9%` live / `-28.8%` snapshot)** |

---

## 2. Three-Phase Root Cause of the Webform Drop & Social CTA Reconciliation

### A. Phase 1 — Immediate `-51.5%` Cliff (`Oct 15–21` `18.86/d` → `Oct 22–28` `9.14/d`, `132 → 64`, `-68` Leads)
1. **`66.2%` (`-45` leads; Google Ads Webforms `64 → 19`, `-70.3%`) = Unspotted ~72h Google Ads Spend Blackout (`Oct 24–27`):**
   - `Oct 15–21` averaged `€140.74/d` (`96.1` clicks/d). Delivery fell `-49.8%` mid-day **Oct 24** (`€70.59`, `32` clicks, `1` lead), went **`-99.9%` dark on Oct 25 (`€0.04`, `1` click, `0` leads) and Oct 26 (`€0.02`, `1` click, `0` leads)**, and resumed mid-day **Oct 27** (`€69.04`, `35` clicks, `2` leads).
   - **Decisive proof the form did not break on Oct 22:** The day full Google Ads delivery resumed (`Oct 29–31`, `€138.66/d`, `89.7` clicks/d), customer webforms rebounded **`+75.1%` to `16.00/d` (`48` in 3 days)** with zero changes to WS Form.
2. **`14.7%` (`-10` leads, `10 → 0`, `-100.0%`) = Cessation of Non-`@pbservices.ge` Office Rapid-Paste Batches:**
   - Real client inquiries (`Dear Sir/Madam...`, `Subject: Inquiry:...`) pasted by Tbilisi staff into the live homepage popup `≤ 5` minutes apart during office hours (`Channel = Direct`, landing `/`), ending Oct 20–21.
3. **`19.1%` (`-13` net leads) = Normal Weekly Channel Variance:** Yandex Organic (`-7`), Yandex Ads (`-4`), Other (`-4`), AI (`-3`), Google Organic (`-1`), partially offset by `+6` non-batch Direct (`7 → 13`, `+85.7%`).

### B. Phase 2 — Sustained `-28.9%` Decline (`Aug 1–Oct 21` `82d` vs `Oct 22–Dec 12` `52d`, `-4.70/d`)
Across the full 82d vs 52d window (`excl. @pbservices.ge`), **`95.3%` (`-4.48/d`) of the drop is external search/ad traffic loss and `4.7%` (`-0.22/d`) is office homepage batch pastes** *(superseding the earlier 10-day `Oct 12–21` `33%` staff estimate, which included `@pbservices.ge` rows in a 10-day denominator)*:

| Customer Webform Channel (`excl. @pbservices.ge`) | Aug 1–Oct 21 (`82d`) | Oct 22–Dec 12 (`52d`) | Daily Delta | % Change | Share of Drop | Verified Upstream Mechanism |
|---|---:|---:|---:|---:|---:|---|
| **Google Organic** | 3.91/d (321) | 2.48/d (129) | **-1.43/d** | **-36.6%** | **30.5%** | Wave 1 post-Sep Spam Update (`Sep 24–Oct 8`) + softer demand; Wave 2 **Nov 10–24 Core Update** (`W45 1,337 → W48 561` GSC clicks, **`-58.0%`**, AvgPos `8.51 → 13.81`, YMYL hit `~2×` harder; Dec Core Update began `Nov 24`). Still `5.00/d` in `Oct 29–31` before Nov 10; `2.47/d` Nov; `2.00/d` Dec 1–12. Google Organic visitor form CVR *rose* (`1.37% → 1.51%`). |
| **Yandex Ads** | 2.48/d (203) | 1.56/d (81) | **-0.92/d** | **-37.1%** | **19.5%** | Agency workbook (`Aug 1–Nov 19`): clicks fell **`-44.5%`** (`149.6 → 83.0/d`; **`-50.4%`** vs Sep `167.0/d`) as CPC jumped **`+84.2%`** (`$0.19 → $0.35`) and campaign `118620449` lost `-87.8%` sessions (`643 → 78/wk`: `AZ -97.6%`, `IR -99.0%`, `KZ -89.2%`, `FR -95.5%`). **Yandex click→webform CVR jumped `+58.8%` (`1.31% → 2.08%`; `Oct 22–28` rose `2.12% → 2.50%`)** — campaign `118620449` did *not* pause and Metrika did *not* drop to 0 in Nov (earlier CSV bug V3–V5 fixed). |
| **Google Ads** | 6.04/d (495) | 5.19/d (270) | **-0.84/d** | **-14.0%** | **18.0%** | API clicks (`Aug 1–Oct 21` vs `Oct 22–Dec 11`) fell **`-20.2%`** (`95.7 → 76.4/d`), while **click→Monday-webform CVR rose `+8.6%` (`6.31% → 6.85%`, `267 / 3,896`)**. Aimers confirms Nov CVR **`8.26%`** matched Oct **`8.36%`** (`+21.8%` vs Aug `6.78%` / Sep `6.81%`; `Nov 1–14` = **`8.98%`**), with **`55.3%` (`114/206`) outside Georgia** (`ZA 43`, `AE 9`, `GB 5`). `/services/bank-account-georgia/` Oct→Nov dip was `66–70%` broad `"bank of georgia"` reverting. |
| **AI, Referrals & Yandex Org.** | 1.85/d (152) | 0.90/d (47) | **-0.95/d** | **-51.3%** | **20.2%** | AI Assistant (`0.76 → 0.33/d`, `-56.8%`, `9.1%`), Other Referrals (`0.68 → 0.42/d`, `-39.1%`, `5.8%`), Yandex Organic (`0.41 → 0.15/d`, `-61.8%`, `5.3%`, compounded by Russia Cloudflare throttling). |
| **Direct (Real Visitors)** | 1.76/d (144) | 1.42/d (74) | **-0.33/d** | **-19.0%** | **7.0%** | Downstream echo of lower paid + organic discovery. |
| **Office Rapid-Paste Batches** | 0.22/d (18) | 0.00/d (0) | **-0.22/d** | **-100.0%** | **4.7%** | Direct homepage batches (`≤ 5` min apart) ended Oct 20–21 (`17.0%` share in narrow `Oct 12–21`, `14.7%` in `Oct 15–21`, `4.7%` over 82d). |
| **Total Customer Webforms** | **16.26/d (1,333)** | **11.56/d (601)** | **-4.70/d** | **-28.9%** | **100.0%** | **`95.3%` external traffic decline + `4.7%` end of office batch pastes.** |

- **External Search Demand Context (`Jul → Nov`):** Unbiased GSC stable-rank sign test (`pos ≤ 10`, `n = 66`): **`48` down vs `18` up (`p < 0.0003`)**; `-15.6%` across `139` stable-rank queries and **`-37.3%`** across `15` core commercial queries. Continuous core Google Ads eligible searches (`impressions ÷ IS`) fell **`-37.6%` (`W38 19,256 → W48 12,009`)**, and all 7 Google Trends relocation/business terms declined (`внж грузии -44%`, `ип в грузии -42%`, `company registration georgia -70%`).
- **SEO Remediation Completed Live:** All `326` YMYL factual fixes + the entire 3-week EN SEO/GEO sprint (`W1–W4`, `13/13` core tasks) were deployed live by `2026-12-11` while Google's December 2026 Core Update (started `2026-11-24`) rolls out.

### C. Phase 3 — Early-December Extra `-18.7%` Drop (`Nov 12.30/d` → `Dec 1–12 10.00/d`)
- Aimers Google Ads (`Dec 1–14` vs `Nov 1–14`) proves **Google Ads Legal spend dropped `-32.6%` (`$1,845.89 → $1,243.94`) and clicks fell `-30.7%` (`1,064 → 737`; conversions `104 → 52`; Legal + Weddings `111 → 55` on `$1,945.98 → $1,334.62`)**:
  - **`Europe+Asia+Middle East`:** spend **`-47.7%`** (`$924.80 → $484.08`), impressions **`-47.3%`**, clicks **`-40.8%`**, conversions `49 → 13` (after delivering `91` Nov conversions at `$17.76` CPA).
  - **`Georgia EN`:** spend **`-31.7%`** (`$428.08 → $292.39`), clicks **`-44.6%`**, conversions `30 → 17`.
  - Aimers report commentary explicitly flags **disapproved ads currently under appeal/support review**.

### D. Why WhatsApp & Telegram Looked Flat in Monday When Website Social Clicks Fell `-28%` to `-40%`
- **Website CTA Clicks Fell in Lockstep with Webforms (`Aug 1–Oct 21` vs `Oct 22–Dec 12` GA4):**
  - `FRL_click_whatsapp` unique users: `7.27 → 5.23/d` (**`-28.0%`**; `596 → 272`; raw clicks `-28.3%`, `741 → 334`).
  - `FRL_click_telegram` unique users: `5.72 → 3.44/d` (**`-39.8%`**; `469 → 179`; raw clicks `-44.1%`, `576 → 203`) — steeper because `~78%` of TG leads are RU.
- **Telegram's `+35.6%` in Monday (`2.52 → 3.42/d`, `207 → 178`) Is 100% CRM Artifact:**
  - Respond.io (`449441`) proves Telegram was **`-100.0%` disconnected (`0` contacts) for 14 days (`Oct 1–14`)** and fell **`-34.3%` on active days** (`360 / 68d = 5.29/d` [`4.39/d` raw] → `181 / 52d = 3.48/d`, `-20.7%` raw).
  - Pre-Oct-22 Monday missed `79` Telegram leads manually logged by staff via `*@pbservices.ge` Webforms (`3` Aug, `30` Sep, `46` Oct 1–21 vs `0` post-Oct-21) plus `136` unsynced Aug Respond.io TG contacts (**`57.5%` pre-Oct-22 Monday capture**), whereas Dec 1 backfilled `43` post-Oct-22 TG leads (**`98.3%` capture**).
- **WhatsApp (`-9.9%` Monday `6.83 → 6.15/d`; `-13.0%` Respond.io `7.65 → 6.65/d`, `-20.8%` vs Sep `8.40/d`):**
  - Cushioned relative to website button clicks (`-28.0%`) by: (1) **Paid Ads converting `6-to-1` via Webforms over WhatsApp** (`85.7%` Webforms vs `14.3%` WA), (2) **direct off-site WhatsApp messages** bypassing the website (GBP, saved numbers, referrals, and Oct 22 `fralenuvole v5.8.6` confirmation-email WA CTAs), and (3) **`3.1 pp` backfill asymmetry** (`92.5%` post-Oct-22 Monday capture after `113` backfilled WA rows vs `89.3%` pre-Oct-22).

---

## 3. Technical, UX, CRM & RUM Forensic Proofs

### A. GA4 `form_start` Flatline (`-2.9%`) & Country-Split Completion Proof
- **Mechanism:** `wp-content/plugins/fralenuvole/assets/js/public-channel-tracking.js` (`populateFormFields()`, lines 197–210) writes attribution cookies into hidden WS Form inputs on every page load and dispatches synthetic `new Event('input', { bubbles: true })`. GA4 Enhanced Measurement ignores `event.isTrusted` (unlike `rum.php:155`), firing `form_start` on passive page renders (`166.6 → 161.7/d`, `-2.9%` vs sessions `-16.7%`).
  - **In-GA4 proofs:** `777` spoofed `€0`-spend Thailand/Georgia `google/cpc` bot sessions on `/services/crypto-license-georgia/` drove `form_start` up `+3,285%` (`13 → 440`) with `0` submits; `/ru/blog/proizvodstvennyj-kalendar-gruzii/` rose `+179.3%` (`439 → 1,226`) with `0` submits; AI/Referral channels log `100%–124%` `form_start / session`.
- **Georgia vs International GA4 User Completion (`FRL_submit_conversions ÷ form_start` unique users):**
  - **International (`non-Georgia`):** **`18.78%` (`638 / 3,397`, `Aug 1–Oct 21`) → `18.90%` (`385 / 2,037`, `Oct 22–Dec 12`, `+0.6%`)**; in `Oct 15–21` vs `Oct 22–28`, **`20.68% → 20.77%` (`+0.4%`)**.
  - **Georgia:** Accounted for **`93.8%` (`61 / 65`) of the `Oct 22–28` GA4 drop** (`83 → 22`, `-73.5%`), driven by Tbilisi staff stopping manual popup entries (`FRL_submit_popup` events/user fell `-33.0%`, `1.79` Oct → `1.20` Nov) + the Oct 24–27 Google Ads blackout.
- **Monday International (`non-+995`) Phone Share:** Held steady across `1,934` customer webforms (`59.1%` pre-Oct-22 → `56.1%` post-Oct-21) and *rose* `43.9% → 60.9%` during `Oct 22–28` (`+995` fell `-66.0%`, blank-phone fell `-66.7%`, international fell `-32.8%`).

### B. Monday `countryShortName` Phone Flags (`50.4% → 0.2%`) — Exact `activity_logs` Proof
- **Pre/Post Distribution (`date4`, non-empty phones):** Pre-Oct-22 had **`50.4%` (`904 / 1,795`) with flags and `49.6%` (`891 / 1,795`) without flags** (`Aug 41.7%`, `Sep 60.9%`, `Oct 1–19 45.2%`, `Oct 20–21 0.0%`); Post-Oct-21 had **`0.22%` (`2 / 897`) with flags** (`99.78%` without).
- **Cross-Channel & Staff Symmetry:**
  - **Respond.io WhatsApp** (never touches website/WS Form): **`50.2%` (`275 / 548`) → `0.0%` (`0 / 327`)** — identical day and ratio as **Webforms** (`50.4%` [`565 / 1,120`] → `0.7%` [`4 / 577`] UTC / `0.17%` `date4`).
  - **Staff `info###@pbservices.ge` leads:** `75.0% → 0.0%` because staff submit them via **the website popup form → Integrately**, whereas typing directly into Monday's UI table (`bernardo gonzalez`, item `13415683106`, Oct 29) sets the flag (`ES`, `1/1 = 100%`).
- **`activity_logs` Mechanism:** Integrately (`rati@pbservices.ge`) **always** created items via API with `countryShortName: ""`. Flags appeared only when Monday users (`Zheno Chugianova`, `uid: 28860677`: `58` clicks `Oct 15–19`, final `3` clicks `2026-10-20 06:10:55–06:11:16 UTC`, **`0` thereafter**; plus earlier batch clicks by `Rati`, `uid: 23325124`, through `Oct 9 13:57 UTC`) clicked Phone cells inside Monday's web UI during triage before setting `status_14` (Consultant), which triggers `Monday Automation (-4)` to duplicate `<Name> (copy)` onto `2026 PB Clients` and move the original item to consultant boards. Verified side-by-side on Oct 12 (`Alex` `+34677252190` clicked by Zheno → `ES` flag vs `Ryan Merrifield` `+34675534073` assigned 55 min later by Omar Ali without clicking Phone → no flag).

### C. 33-Day Trusted Browser RUM Funnel (`Nov 12 – Dec 14, 2026`, `23,973` Views) & Infra Leaks
- **Trusted Form Funnel (`event.isTrusted === true` in `rum.php:155`):**
  - `1,536` `form_start` (`77.0%` / `1,182` passive browser autofills with `0` typing; `289` typed).
  - `344` `submit_attempt` → **`282` `submit_ok` (`82.0%` overall: `84.0%` International [`163/194`] vs `79.5%` Georgia [`116/146`]; `0` `submit_failed`; `1` `submit_unresolved`)**.
  - Permanently lost `submit_blocked` views: `field_225` Name = **`28`** (`0.85/d`, `8.1%` of submitters); `field_226` Email = **`13`** (`0.39/d`, `3.8%`); **`field_227` Phone = `10` permanently lost out of `15` blocked (`0.30/d`, `2.9%` of submitters: `7` International = `0.21/d` [`~6.4/mo`] + `3` GE)** — a minor pre-existing leak (`0%` of the Oct 22 delta).
- **Confirmed Page-Load Infra Leaks (Separate Ongoing Losses):**
  1. **Russia CDN throttling:** **`46.3%`–`67.9%` of visitors physically in Russia fail to finish loading** (Cloudflare ISP throttling; ~`1–2` leads/wk at risk; non-Cloudflare/Beget routing pending). *Never conflate physical visitors in `country = RU` with Monday `Language = RU`.*
  2. **Paid ad edge-cache bypass:** **`11.0%` of Paid visits (`17.0%` Paid Desktop) fail to finish loading** vs `3.8%` Organic (`gclid`/`yclid`/`gbraid` bypass Cloudflare cache; ~`3` leads/wk at risk).

### D. Integrately, WS Form (`Form 12`) & Server Pipeline State (`2026-12-14`)
- **Flow 1 (WS Form → `webhooks-wsform.php` async WP-Cron webhook → Integrately → Monday & Respond.io):**
  - Leads **never** travel via email to Monday. Team notification emails rewrite WP `admin_email` (`francesco.csto@gmail.com`) to authenticated `info@pbservices.ge` / `elene@pbservices.ge` via **FluentSMTP** (`force_from_email = yes`, Google Workspace).
  - `Monday_WF ÷ wp_wsf_form_stat` steady: `Oct 14–21: 85.2%` (`161/189`), `Nov: 83.2%` (`390/469`), `Dec 1–12: 84.6%` (`132/156`); ~15% spread = mobile repeat submit taps deduplicated in Monday. `wp_wsf_submit` auto-purges after **`7` days** (`action_database_expire_duration = 7`).
  - **1 isolated silent webhook drop rescued:** `wp_wsf_submit` `#855` (`2026-12-08 14:55:01 UTC`, `Дмитрий`, `spaceace480@gmail.com`, TG `@spaceace480`, PIN `VPPT5ENCMXJ5`, `/ru/uslugi/individualnyj-predprinematel/`) archived at `audit_20261214/lost_lead_855_20261208.json`.
- **Flows 2 & 3 (Respond.io → Integrately → Monday, Post-Dec-1 Fix):** `Dec 1–13` keyed match is **`100.0%` (`45/45`) Telegram** and **`98.7%` (`78/79`) WhatsApp** (1 unmatched row had `phone=None, email=None`).
- **Form 12 (`field_227` & Submit UX) Live State (`2026-12-14 02:09 UTC`):**
  - Dec 13 removal of `Validate Number` + `Return Format = E164` stripped selected country flags (`#903` bare CN `13812345678` misguessed as US `+1` & rejected/dropped by Respond.io; `#905` Gulf `0501234567` coerced to `+995`; `#906` real customer `Onnik` submitted `'+995 5'`).
  - **Restored live `2026-12-14 02:09 UTC`:** `Validate Number = on` + `Return Format = E164` (`Initial Country = GE`; `fralenuvole` `phone-validation.php` blanks only invalid prefixes so Respond.io never drops a contact) + **`Hide Form When Shown` (`action_message_form_hide = on`)** on Weekday & Weekend `Show Message` actions.
  - **Ready in `fralenuvole` (`5fb3227`):** `modules/wsform/wsform.php` translates the 4 `intl_tel_input_label_*` phone error hints for RU/AR/ZH (awaiting live deploy + Kinsta site/edge cache purge + Polylang strings).
- **Other Verified Non-Issues:** Oct 22 `08:51` asset timestamp was only `fralenuvole v5.8.6` email-template directives (`@@include@@`/`@@cta@@`); `ws-form-pro` was `1.12.16` (Oct 19) → `1.12.26` (Dec 9); IP `193.122.108.213` (`23.1%` of raw HTTP sample) is PB Services' own `SevallaCacheWarmer/1.0` (active since Oct 17); `flags@2x.png` 404 is cosmetic retina sprite fallback (`flags.png` returns `200`).

---

## 4. Mandatory Analytical Guardrails (14 Failure Modes Banned for Future Runs)

1. **No baseline dilution:** Never average a falling month into the baseline; show `Normal → Current`, `Peak → Current`, and recent `14d`.
2. **Calendar-length normalisation:** Always normalise uneven periods (`31d`, `30d`, `82d`, `52d`) to `/d` or `/wk`.
3. **CRM reclassification & backfill symmetry:** Cross-check Monday social channels against **Respond.io API** AND **GA4 button-click unique users** (`FRL_click_whatsapp`, `FRL_click_telegram`), accounting for Oct 1–14 TG outage, Oct 23 attribution change, and Dec 1 post-Oct-22-only backfill.
4. **GA4 `totalUsers` vs `eventCount`:** Always evaluate `FRL_submit_*` and `FRL_click_*` on `totalUsers` alongside `eventCount ÷ totalUsers` (`FRL_submit_popup` hit `1.79` events/user in Oct from Tbilisi office entries).
5. **Never bundle Paid Search or Languages:** Always separate `google/cpc` vs `yandex/cpc` and `EN` vs `RU` (and keep `country = RU` physical visitors distinct from `Language = RU` leads).
6. **Strip spoofed `€0`-spend `cpc` traffic:** Reconcile GA4 `google/cpc` against Google Ads API clicks (`777` Nov Thailand/Georgia junk sessions on `/services/crypto-license-georgia/`).
7. **Monday `_lang` fallback:** Never derive language from `Page URL` alone; fall back to Monday's `Language` column when URL is blank.
8. **Google Trends niche clipping:** Always triangulate Trends against **Google Ads Eligible Searches (`impressions ÷ IS`)** and **GSC stable-rank query partitions**.
9. **Trusted RUM over raw GA4 `form_start`:** Never use GA4 `form_start` as human form intent (`public-channel-tracking.js` fires synthetic `input` events on hidden inputs at page load); use trusted `fralenuvole` RUM (`rum.php:155`, `event.isTrusted`) or country-split GA4 `FRL_submit_conversions ÷ sessions`.
10. **Monday `(copy)` automation trap:** Never filter out `"(copy)" in item.name` on Board `18392721321` — `Monday Automation (-4)` duplicates ~98% of assigned leads as `<Name> (copy)` onto `2026 PB Clients` when moving originals to consultant boards.
11. **Monday `countryShortName` trap:** Blank `countryShortName` on Monday Phone columns is normal API/Integrately behavior (`""`), not missing `E.164` prefixes from WS Form.
12. **Staff entry window & reattribution trap:** Always strip `*@pbservices.ge` from customer Webforms, detect non-`@pbservices.ge` office Direct homepage rapid-paste batches (`≤ 5` min apart), and evaluate shares across full multi-month baselines rather than 7–10 day windows.
13. **Agency workbook trailing-zero trap:** Check max active date in manual spreadsheets before computing daily averages (`yandex_agency_report_20261119.xlsx` has `0.00` template rows on `Nov 20–30`).
14. **Verify WP-CLI over SSH, not Kinsta MCP:** Kinsta MCP `environments_wp-cli` returns `404`; always run read-only WP-CLI / MySQL checks over SSH (live port `51137`, staging `27571` per `~/code/knowledge/FACTS.md`).

---

## 5. Open Priorities for Next Lead Investigation Sessions

1. **Paid Ads Recovery Follow-Ups (Highest Lead Impact):**
   - **Google Ads (`-32.6%` Dec 1–14 Legal spend / `-30.7%` clicks):** Confirm Aimers resolved the disapproved ads, restored international delivery on `Europe+Asia+Middle East` (`-47.7%` spend) and `Georgia EN` (`-31.7%` spend), reallocated idle Wedding/RU caps to budget-capped `work permit | en` & `Georgia EN`, and added bank negatives (`chase bank`, `luma capital one`, `basis bank`, `liberty bank registration`).
   - **Yandex Direct (`-44.5%` clicks / `-50.4%` vs Sep):** Obtain post-Nov-19 Yandex export and confirm PPC specialist checked campaign `118620449` UI for geo/targeting exclusions (`AZ`, `IR`, `KZ`, `FR`).
2. **Engineering & Pipeline Updates:**
   - **`fralenuvole` phone error translations (`5fb3227`):** Deploy `modules/wsform/wsform.php` to live `pbservices.ge`, purge Kinsta site + edge cache, and enter RU/AR/ZH strings in Polylang.
   - **`lead-investigation` v3.1 methodology upgrade (DONE `2026-12-14`):** `metrics.py`, `probes/{ads,daily_pattern,crm_sync,form_ux}.py`, `audit_gate.py` (`C11m–p`), and `SKILL.md` now separate `staff_proxy` (`info###@pbservices.ge`) and `office_batch` Direct homepage bursts out of visitor Webforms, detect daily paid blackouts & 3d rebounds, audit multi-period CRM asymmetry & inbox blackouts, read multi-day trusted RUM funnels, clip Yandex trailing zero rows, and enforce the 3-point Negative-Control Protocol (`bash check.sh` `ALL GREEN`).
   - **Next full v3 `lead-investigation` run (`Jul 1 – Dec 31+`):** Measure post-sprint Google Organic recovery (`326` YMYL fixes + `W1–W4` EN SEO/GEO sprint completed Dec 11, during Dec 2026 Core Update) and December paid-ads rebound.
3. **Ops & Infra Follow-Ups:**
   - Confirm owner/team outreach decision on rescued Dec 8 Russian inquiry `#855` (`Дмитрий`, `spaceace480@gmail.com`, `audit_20261214/lost_lead_855_20261208.json`).
   - Track Russia non-Cloudflare/Beget routing (`46.3%` unfinished RU loads) and paid ad query-string edge-cache hit rate (`11.0%` unfinished Paid loads).
