---
id: "cd02e2f1-245d-43f7-858d-e4149bd98cf6"
title: "pbservices.ge YMYL Content Audit — Batch 2B (Company Registration) & Tier 1 Staging Handoff (Nov 2026)"
description: "Handoff for pbservices.ge YMYL Content Audit Batch 2B (Company Registration — 4 English pages, posts 19547, 43633, 5630, 12650) and overall Tier 1 completion on Kinsta Staging (14 pages audited, 67 verified edits applied, 2 redirect candidates, Sheet ranges, report paths, and sign-off items)."
status: "active"
created_at: "2026-11-24T05:21:53.729Z"
updated_at: "2026-11-24T05:21:53.729Z"
content_hash: "dfbdc3c182954ad1ebb6e79a792615a39af7e1a97650726ca46bad991e2ce670"
source_paths:
  []
session_ids:
  - "955cda94-dc99-4600-a6e1-582d528da75e"
memory_body_ids:
  []
---

# pbservices.ge YMYL Content Audit — Batch 2B (Company Registration) & Tier 1 Staging Handoff (Nov 2026)

Related: `00585acb-1812-4d8c-9cc2-24ba860e1cfc` (Batch 1 Verified Fact Sheet & IE Handoff).

## Deliverables & Locations

- **Local Markdown reports:** `/home/francesco/Documents/Reports/pbservices.ge/content-audit/`
  - `facts-company-registration.md`
  - `pages/services-company-registration-georgia.md`
  - `pages/blog-4-mistakes-registering-an-llc-in-georgia.md`
  - `pages/blog-register-an-llc-in-georgia.md`
  - `pages/blog-how-to-open-llc-in-georgia.md`
- **Google Sheet tabs synced:**
  - `'Fact Sheet'!A17:F20`
  - `'YMYL Corrections'!A78:H96`
  - `Backlog!J12:M15`

## Batch 2B Summary (Company Registration — 4 English Pages)

19 issues found; 12 verified edits applied and verified (`HTTP 200`, caches flushed) on Kinsta Staging (`stg-pbservicesge-staging.kinsta.cloud`); 1 legal/tax `Sign-off` item and 1 redirect candidate left `No`.

1. **`/services/company-registration-georgia/` (Post `19547`, Greenshift — 5 edits `On Staging`)**
   - Validated 103 Gutenberg block JSON payloads; updated `_genesis_title` and `_genesis_description`.
   - Fixed duplicated brand suffix in title (`Company Registration in Georgia — Remote LLC Setup (2026) - PB Services Georgia`).
   - Corrected `0-20% corporate tax` and 1% SBS mix-up to `0–15% corporate profit tax` (Estonian model; 20% is PIT, 1% SBS is IE-only).
   - Aligned corporate bank opening timeline to `typically 2–5 business days after bank KYC approval`.
   - Removed duplicated Card 1 copy from `Manage your company`.
   - Fixed inverted NAPR name-duplication claim (`Company names can be duplicated` → `NAPR rejects identical names`).

2. **`/blog/4-mistakes-registering-an-llc-in-georgia/` (Post `43633` — 3 edits `On Staging`)**
   - Fixed typos (`threating` → `threatening`, `fintech services that exists` → `fintech services that exist`).
   - Clarified Virtual Zone IT entities still carry `5% dividend tax` on profit distributions.

3. **`/blog/register-an-llc-in-georgia/` (Post `5630` — 4 edits `On Staging`, 1 `Sign-off`)**
   - Removed discontinued World Bank `Doing Business 2020` intro and meta description.
   - Fixed statutory name `Law on Enterprises` → `Law of Georgia on Entrepreneurs`.
   - Updated double-taxation treaty count from `57` to `58 agreements`.
   - Clarified funded pension contribution as `2% employer (+ 2% employee)` for Georgian citizens/permanent residents.
   - **Left `No` (`Sign-off`):** pre-2022 `GEL 100` state registration fee (confirm exact 2026 NAPR LLC fees: 200 / 400 GEL).

4. **`/blog/how-to-open-llc-in-georgia/` (Post `12650` — 6 issues logged `No`, Recommend 301 Redirect)**
   - Directly cannibalizes `/blog/register-an-llc-in-georgia/` and contains outdated/inaccurate claims (`Open a LLC` typo, `"UK bank accounts take two years"`, `"rubles"`, `March 2023` copy, outdated `110/210 GEL` fees, conflating FIZ with International Company status).
   - Recommended action: **301 redirect** to `/blog/register-an-llc-in-georgia/`.

## Tier 1 Overall Status & Handoff

- **All 4 Tier 1 priority clusters complete on Kinsta Staging** (Crypto License, Individual Entrepreneur, Open Bank Account, Company Registration): **14 pages audited**, **67 verified YMYL/factual/copy fixes applied on Staging** across 12 active pages (`Applied? = On Staging`).
- **2 redundant/broken blog posts flagged for 301 redirect:** `georgia-solo-entrepreneurs-in-24-hrs` and `how-to-open-llc-in-georgia`.
- **Remaining `No` rows** in `'YMYL Corrections'` are strictly `Sign-off` items for PB legal/tax review plus the 2 redirect candidates.
- **Next steps:** Review/push Tier 1 changes from Kinsta Staging to Live, or continue to **Batch 3** (Secondary Crypto + Work Permits & Residency + Taxation & CRS).
