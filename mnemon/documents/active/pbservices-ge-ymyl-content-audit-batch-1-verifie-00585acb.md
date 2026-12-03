---
id: "00585acb-1812-4d8c-9cc2-24ba860e1cfc"
title: "pbservices.ge YMYL Content Audit — Batch 1 Verified Fact Sheet & IE Handoff (Nov 2026)"
description: "Verified Nov 2026 regulatory fact baseline for Georgia Individual Entrepreneur (Tax Code, Decree 415, SDA Work & IT Residence Permits) and Crypto/VASP licensing (NBG Decree 94/04 & 52/04), plus Batch 1B audit findings, PB legal/tax sign-off flags, 301 redirect recommendation, and report/Sheet locations for pbservices.ge."
status: "active"
created_at: "2026-11-24T04:16:46.008Z"
updated_at: "2026-11-24T04:16:46.008Z"
content_hash: "f515e73d9b3e2ff925b24ff7792f6ca9f5890492aafd36242db852b7f47a14e7"
source_paths:
  []
session_ids:
  - "64ed06e6-316f-4a9d-86f7-8eafc0234be2"
memory_body_ids:
  []
---

# pbservices.ge YMYL Content Audit — Batch 1 (Individual Entrepreneur & Crypto License, Nov 2026)

Related: `d91e8f12-8825-4df8-b4b7-33149660a70b` (SEO/GEO opportunities workbook identifying the Individual Entrepreneur topic split between `/services/individual-entrepreneur-georgia/` and `/blog/individual-entrepreneur-registration-in-georgia/`).

## Deliverables & Locations

- **Local Markdown reports:** `/home/francesco/Documents/Reports/pbservices.ge/content-audit/`
  - `facts-individual-entrepreneur.md` — verified IE statutory baseline
  - `pages/services-individual-entrepreneur-georgia.md` (7 issues)
  - `pages/blog-individual-entrepreneur-registration-in-georgia.md` (10 issues)
  - `pages/blog-residence-permit-georgia-as-individual-entrepreneur.md` (6 issues)
  - `pages/blog-georgia-solo-entrepreneurs-in-24-hrs.md` (6 issues)
- **Google Sheet tabs updated:** `'Fact Sheet'` (`A2:F11` IE + `A12:F22` Crypto License), `'YMYL Corrections'` (`A2:G54`, 53 rows with paste-ready copy in Column E), and `'Backlog'` (`J5:M8`).
- **Status:** Batch 1 (7 pages across Crypto License + Individual Entrepreneur) complete; Batch 2 (Open Bank Account + Company Registration) pending.

## Verified Regulatory Fact Sheet (Nov 2026)

### Individual Entrepreneur (Matsne Tax Code consolidated through 28 Oct 2026; live `sda.gov.ge` Aug 2026)
- **Small Business Status (SBS) rate & cap:** 1% on gross turnover up to 500,000 GEL/year (~USD 180k–185k). Not automatic — requires separate application via `rs.ge` after IE registration.
- **Exceeding 500,000 GEL:** Rate rises to **3%** on gross turnover for the rest of the calendar year (not 20%). SBS is revoked only if exceeded in **2 consecutive calendar years** (Tax Code Art. 89–90).
- **SBS effective date (Tax Code Art. 89(1)):** 1st day of the calendar month following the month of application (registration-month income taxed at 20% PIT). *Needs PB tax sign-off because Blog #1 claims same-day.*
- **Prohibited SBS activities (Government Decree No. 415):** Licensed activities, gambling, financial/FX, medical, architectural, staffing, and consulting services (incl. legal, tax, financial & business consulting).
- **Monthly filing:** Electronic `rs.ge` declaration & 1% payment due by the 15th of the following month; zero declarations are mandatory even with 0 GEL income.
- **VAT threshold:** 100,000 GEL cumulative Georgian-sourced taxable turnover over 12 continuous months triggers 18% VAT; foreign SaaS/ad purchases may trigger reverse-charge VAT.
- **2026 Work Permit prerequisite:** Work & IT Residence Permits require a prior Work Activity Right (Work Permit) + unique code from the LEPL State Employment Promotion Agency. *Confirm exact March vs. May 2026 effective date with PB legal.*
- **Work Residence Permit (IE):** 50,000 GEL annual turnover (preceding 12 months) + monthly income >= 5x subsistence minimum + apply >= 40 calendar days before stay expires (no 90-day upper cap; C-visas cannot convert).
- **New IT Residence Permit for SBS IEs:** Open to SBS IEs in IT codes (`58.21, 58.29, 62.01–62.03, 62.09, 63.1, 63.12`) with >= 2 years IT experience, >= $25,000 USD/year IT income (>= 2 payments, >= 30 days apart), and a Work Permit; **exempt from the 40-day rule**.
- **Official SDA Residence Permit fees:** 300 GEL (30 calendar days), 450 GEL (20 calendar days), 600 GEL (10 calendar days) for both Work & IT permits.

### Crypto License / VASP (NBG & Matsne, verified 24 Nov 2026)
- **Regulator & start:** National Bank of Georgia (NBG); mandatory VASP framework effective 1 Jan 2023.
- **Core decree:** NBG President Decree No. 94/04 (adopted 13 Jun 2023, effective 1 Jul 2023; amended through 26 Aug 2026).
- **Stablecoin ICO rule (2026):** NBG President Decree No. 52/04 of 6 March 2026 (Rule for ICO of a Stablecoin by a VASP).
- **State registration fee:** 5,000 GEL (Law on Registration Fees Art. 7(1^1)(h)). *Confirm resubmission fee rule with PB legal.*
- **Active register (20 Nov 2026):** 45 active VASPs (`0001-9404` to `0046-9404`). First registered: `0001-9404` New Digital Technologies LLC (Mycoins), 22 Nov 2023. Notable dates: WhiteBIT (`0007-9404`) 11 Apr 2024; GeCrypto / Smartfinservice LLC (`0018-9404`) 16 Oct 2024; Bybit Georgia Limited (`0019-9404`) 24 Oct 2024.
- **7 regulated VASP activities:** Exchange (incl. kiosks), Transfer, Safekeeping/administration, Portfolio management (excl. collective), Trading platform administration, Lending, ICO & ICO-related services.
- **Prohibitions:** Virtual assets are not legal tender (Organic Law on NBG Art. 39^1(2)); standalone VASPs cannot perform unrelated business activities.
- **2025–2026 supervisory requirements (*needs PB legal sign-off against 26 Aug 2026 consolidated text*):** Minimum supervisory capital of 150,000 GEL (exchange/transfer), 250,000 GEL (other services), 350,000 GEL (trading platform); independent audit within 12 months; 8-year version retention; 1-month complaint review SLA; monthly NBG stats by the 10th.

## Batch 1B Key Audit Findings & Sign-Off Flags (4 IE Pages)

1. **`/services/individual-entrepreneur-georgia/` (7 issues):** Omits Decree 415 prohibited activities (claims "no limitation"), misses `GEL` currency label and 3%/2-year cap rule, stale USD 200k conversion, omits 2026 Work Permit & 100k GEL VAT threshold; 8/12 images missing `alt`; missing `FAQPage` JSON-LD.
2. **`/blog/individual-entrepreneur-registration-in-georgia/` (10 issues):** Claims same-day SBS effect (flagged for PB tax sign-off vs. Art. 89(1)); mistranslated `"no need to print on any documents"` (Russian `печать` -> company stamp/seal); omits Apostille on remote POA, zero-declaration rule, business consulting exclusion, and NAPR fees.
3. **`/blog/residence-permit-georgia-as-individual-entrepreneur/` (6 issues):** Omits the 2026 IT Residence Permit for SBS IEs; falsely claims a 90-day cap on the 40-day rule; `<3 months old IE -> 6-month permit without 50k GEL turnover` is absent from `sda.gov.ge` (confirm with PB legal if abolished); align Work Permit date (`May 2026` vs. `March 1, 2026`).
4. **`/blog/georgia-solo-entrepreneurs-in-24-hrs/` (6 issues — Recommend 301 redirect):** Wrong 20% tax-above-threshold claim (should be 3%), unverified AI stats (`94%`, `78%`, `85%`, Cargon), cancelled World Bank Doing Business ranking, FIZ corporate rules mixed into IE post, only 3 clicks in 90d. Recommend 301 redirect to `/blog/individual-entrepreneur-registration-in-georgia/`.
