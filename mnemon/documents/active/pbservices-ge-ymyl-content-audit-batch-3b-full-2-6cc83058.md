---
id: "6cc83058-44ff-432a-a8a9-2bc48ecf2e06"
title: "pbservices.ge YMYL Content Audit — Batch 3B & Full 26-Page English Staging Handoff (Nov 2026)"
description: "Final handoff for the pbservices.ge 26-page English YMYL Content Audit on Kinsta Staging (Batch 3B details, 93 applied edits across 24 pages, 20 Sign-off items, automated Greenshift DOM/CSS & link verification results, user decision to keep gerogia slug, selective WP-CLI Staging-to-Live sync plan, and pending GEO/SEO pass scope)."
status: "active"
created_at: "2026-11-24T06:24:04.078Z"
updated_at: "2026-11-24T06:24:04.078Z"
content_hash: "79a45444cb4dcc8ce7320a9b34b6cbc1c5d582bef656660bf368215e3ca0a352"
source_paths:
  []
session_ids:
  - "cfcbab28-5b6e-4cc4-8261-f12a9e18d2ef"
memory_body_ids:
  []
---

# pbservices.ge YMYL Content Audit — Batch 3B & Full 26-Page English Staging Handoff (Nov 2026)

Related:
- `00585acb-1812-4d8c-9cc2-24ba860e1cfc` (Batch 1 Verified Fact Sheet & IE Handoff)
- `cd02e2f1-245d-43f7-858d-e4149bd98cf6` (Batch 2B Company Registration & Tier 1 Staging Handoff)
- `27cad655-9c89-4eb7-b57d-186b12d6b8f4` (Replacing staging host in live WP DB)

## Completion Status (All 26 English Backlog URLs Audited)

All 26 English pages in the Google Sheet (`1jfTzd6IXGev8n-eInxXVkM6J6Ji9i8_o3meQ1wqrpnQ`) are audited and synced across `Backlog` (rows 2–27), `Fact Sheet` (rows 2–25), `YMYL Corrections` (rows 2–126), and a plain-English SEO overview tab (`A1:G28`, subsequently renamed by user).

- **125 total YMYL/factual/copy issues** logged in `'YMYL Corrections'`:
  - **93 verified edits applied `On Staging`** across 24 active pages (8 Greenshift service pages + 16 blog posts; Gutenberg/Greenshift JSON payloads validated, caches flushed, HTTP 200 verified; pre-edit backups in `/tmp/staging-backups/`).
  - **12 rows marked `301 redirect`** (2 redundant/broken posts not yet redirected):
    - `/blog/georgia-solo-entrepreneurs-in-24-hrs/` → `/blog/individual-entrepreneur-registration-in-georgia/`
    - `/blog/how-to-open-llc-in-georgia/` → `/blog/register-an-llc-in-georgia/`
  - **20 rows left `No`** — `Sign-off` items awaiting PB Services legal/tax/client confirmation (e.g., Aug 2026 Decree 94/04 capital/audit clauses, Tax Code Art. 89(1) SBS 1st-of-next-month start rule, March vs. May 2026 work permit date, 6k vs. 12k GEL 3rd-violation fine, `<3-month IE` residency exemption, 2026 NAPR fees, SOLO fee, USD bond yield wording, plus 2 company-age/fee placeholders).
- **Live site (`pbservices.ge`) remains untouched.**

## Batch 3B Summary (Taxation & CRS + Legal & Fintech — 7 Pages)

16 issues found; 15 applied `On Staging`, 1 `Sign-off` left `No`:

1. **`/services/tax-residency-georgia/` (Post `19509`, Greenshift — 4 applied):** 108 blocks validated. Replaced CRS bank-secrecy guarantee red flag, fixed overstated DTA foreign-rental/dividend exemption, replaced duplicated copy in `Monitoring and renewing`, fixed typos, stale `7,500 USD` FX, and `55` → `58` DTAs.
2. **`/blog/individual-property-taxes-georgia-guide/` (Post `11354` — 4 applied):** Fixed statutory deadline (`1-st of October` → **November 1** declaration / **November 15** payment, Tax Code Art. 205), clarified 40,000 GEL exemption applies to household (family) income, removed discontinued World Bank Doing Business reference, fixed typos (`rend`, `income income`, `Georgia 18%`).
3. **`/blog/vat-in-georgia/` (Post `44584` — 1 applied):** Fixed `We also offers` → `We also offer`.
4. **`/blog/corporate-income-tax-in-georgia/` (Post `44626` — 1 applied):** Fixed CIT gross-up math error (`multiplying` → `dividing` the taxable base by `0.85`/`0.95`).
5. **`/services/legal-services-georgia/` (Post `20975`, Greenshift — 2 applied):** 78 blocks validated. Removed duplicated `- PB Services - PB Services Georgia` title suffix via `_genesis_title` and fixed 2 grammar errors.
6. **`/services/accounting-services-georgia/` (Post `20872`, Greenshift — 2 applied):** 72 blocks validated. Fixed 2 grammar errors.
7. **`/blog/how-to-open-brokerage-account-in-gerogia/` (Post `22325` — 2 applied, 1 `Sign-off`):** Reframed expired 2025/2026 corporate bond issues as historical examples and fixed typos (`Citizens of Russian`, `exempt for tax`). **User decision:** leave misspelled `gerogia` URL slug as-is (do not rename/redirect).

## Automated Staging Verification Results

- **Live vs. Staging Greenshift DOM/CSS check (all 9 service pages):**
  - All 8 assistant-edited service pages (`/services/individual-entrepreneur-georgia/`, `/services/bank-account-georgia/`, `/services/company-registration-georgia/`, `/services/work-permit-georgia/`, `/services/visa-residency-georgia/`, `/services/tax-residency-georgia/`, `/services/legal-services-georgia/`, `/services/accounting-services-georgia/`) **PASSED identically** — HTTP 200, 0 missing `gspb_*` IDs, identical `<section>`, `<style>` (146–231 inline tags/page), and heading counts, 0 PHP errors.
  - `/services/crypto-license-georgia/` showed only the expected diff (H3 `34 → 35`, `gspb_*` `85 → 88`) from the user's manual Gutenberg edit adding the Trading Platform card.
- **Link preservation check (23 assistant-edited posts):**
  - **0 existing `<a href>` links removed, altered, or broken.**
  - **1 link intentionally added:** Post `42949` (`gecrypto`) links to `https://stg-pbservicesge-staging.kinsta.cloud/services/crypto-license-georgia/` (must be rewritten to `pbservices.ge` on Live push).

## Deployment & Remaining Work

1. **Selective Staging → Live push (once approved):** Use a targeted SSH + WP-CLI sync script for only the approved Post IDs (`post_content`, `_genesis_title`, `_genesis_description`)—**never** Kinsta's full Staging-to-Live DB push (which would overwrite Live leads/form submissions). Back up Live post content/meta first, rewrite `stg-pbservicesge-staging.kinsta.cloud` → `pbservices.ge` (verify `0` staging URLs remain), run `wp post update`, and flush Live cache.
2. **Sign-off pass:** Apply any of the 20 remaining `Sign-off` rows once confirmed by PB Services legal/tax/client team.
3. **Full GEO/SEO pass (not yet started beyond 4 title fixes & 1 meta fix):**
   - Add missing image `alt` texts across 4 Tier 1 service pages (`crypto-license` 5, `individual-entrepreneur` 8, `bank-account` 8, `company-registration` 8).
   - Add `FAQPage` JSON-LD / GEO answer blocks & comparison tables where missing, tune low-CTR titles/metas, and tighten internal links between spokes and service pages.
   - Configure the 2 blog `301 redirect`s and verify legacy `/service/crypto-license-georgia/` 301 redirect.
   - Monitor Post `42949` (`gecrypto`) title change in GSC for 2–4 weeks post-launch.
4. **Out of scope for this pass:** Remaining lower-priority English posts and `/ru/`, `/ar/`, `/zh/` locales.
