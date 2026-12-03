---
id: "59383cc7-70a0-4dae-b5d3-047a37aabb2a"
title: "pbservices.ge — staging host hardcoded in production content: 13 pages + 1 shared block (Nov 2026)"
description: "Inventory of stg-pbservicesge-staging.kinsta.cloud image URLs baked into live WordPress content (11 pages in post_content, 2 only in Greenshift CSS meta, 1 reusable block used by both page templates), with the verification that pbservicesge.kinsta.cloud itself appears nowhere in the DB, the 11 image files confirmed present on live, and the Better Search Replace fix plan."
status: "active"
created_at: "2026-11-10T11:30:24.575Z"
updated_at: "2026-11-10T11:30:24.575Z"
content_hash: "0f9df954971e1d3ab413e8e9619c398f8b2b2695d41dbdfa272bf0e862d65448"
source_paths:
  []
session_ids:
  - "85de985f-85b6-4c53-8e18-81594f99affc"
memory_body_ids:
  []
---

# pbservices.ge — staging host inside production content

Follow-up to `7d511691-c5b1-4600-8a6f-535c34178fa7` (that document owns the
`pbservicesge.kinsta.cloud` access-log diagnosis and the non-canonical-host 301 proposal). This pass
answers two narrower questions and closes one of the gaps that document listed as unverified.

## 1. `pbservicesge.kinsta.cloud` in the production DB: zero

Read-only `SELECT`s against the live database, table prefix `wp_`, `home` and `siteurl` both
`https://pbservices.ge`:

| Table | Rows containing `pbservicesge.kinsta.cloud` |
|---|---|
| posts (`post_content`) | 0 |
| postmeta | 0 |
| options | 0 |
| termmeta | 0 |
| usermeta | 0 |
| comments | 0 |
| terms | 0 |

So no page on the site links to that host; the Googlebot hits come from Google re-checking the old
address on its own. The canonical gap is also closed: fetching a page *through the alias from the
server itself* returns
`<link rel="canonical" href="https://pbservices.ge/services/bank-account-georgia/">`, so the alias
points crawlers at the real domain and cannot compete with it. Staging separately returns
`x-robots-tag: noindex, nofollow, nosnippet, noarchive` plus a `noindex, nofollow` meta tag, so it
cannot be indexed (its 34 GA4 sessions in 28 days are the team working on it). The alias host itself
had 0 sessions in GA4 over 28 days.

## 2. The real defect: the *staging* host is baked into live content

`stg-pbservicesge-staging.kinsta.cloud/wp-content/uploads/...` appears in 12 posts, 5 postmeta rows
and 1 option. It is a live breakage risk (kill or rename staging and those images 404) and it leaks
the staging address into public HTML.

Pages with staging URLs in `post_content` — 11 pages, 59 references (base `https://pbservices.ge`):

| Path | Refs | Staging images |
|---|---|---|
| `/ru/uslugi/individualnyj-predprinematel/` | 4 | remote-work.jpg, open-business-georgia.jpg |
| `/ru/uslugi/lichnyj-schet-v-gruzinskom-banke/` | 12 | solo-bank-account.jpg, personal-bank-account.jpg |
| `/ru/uslugi/registracziya-biznesa-v-gruzii/` | 4 | company-3-1024x576.jpg, skyscraper.jpg |
| `/services/bank-account-georgia/` | 4 | wealth-management.jpg, tbc-building-768x512.jpg |
| `/services/crypto-license-georgia/` | 2 | crypto-investment.jpg |
| `/lp/individual-entrepreneur-georgia-en/` | 4 | remote-work.jpg, open-business-georgia.jpg |
| `/lp/company-registration-georgia-en/` | 3 | company-3-1024x576.jpg, skyscraper.jpg |
| `/lp/bank-account-georgia-en/` | 6 | personal-bank-account.jpg, wealth-management.jpg |
| `/ru/lp/individualnyj-predprinematel-ru/` | 4 | remote-work.jpg, open-business-georgia.jpg |
| `/ru/lp/registracziya-biznesa-v-gruzii-ru/` | 4 | company-3-1024x576.jpg, skyscraper.jpg |
| `/ru/lp/lichnyj-schet-v-gruzinskom-banke-ru/` | 12 | solo-bank-account.jpg, personal-bank-account.jpg |

Post IDs in the same order: 18698, 20476, 20496, 20474, 36597, 48679, 48711, 48721, 48704, 48714,
48726.

**Two pages carry the URL only in Greenshift CSS meta** (`_gspb_post_css`), with no staging string in
their text — a content-only find-and-replace would miss them:

| Post | Path | Staging image |
|---|---|---|
| 37001 | `/ru/uslugi/poluchenie-kriptoliczenzii-gruzii/` | crypto-investment.jpg |
| 43816 | `/ru/uslugi/liczenziya-platezhnogo-provajdera-gruzii/` | payment-service-provider.jpg |

Postmeta rows holding the string: 20496, 37001, 43816, 48711, 48714.

**One reusable block spreads it everywhere.** Block `Service Partners` (ID 33547, image
`cyprus-vs-georgia.png`) is used by the templates `Single item: Service` (24885) and
`Single item: Landing Page` (48674), so that staging image renders inside *every* service page and
*every* landing page, beyond the 13 items listed.

Confirmed live: `/services/bank-account-georgia/` serves `wealth-management.jpg` and
`tbc-building-768x512.jpg` from the staging host.

## 3. Fix is safe: all 11 image files already exist on live

Checked under the same upload paths on the live server — all present: 2020/09/remote-work.jpg,
2023/06/open-business-georgia.jpg, 2020/11/wealth-management.jpg, 2023/12/tbc-building-768x512.jpg,
2019/10/solo-bank-account.jpg, 2020/11/personal-bank-account.jpg, 2023/11/company-3-1024x576.jpg,
2023/11/skyscraper.jpg, 2024/12/crypto-investment.jpg, 2025/12/payment-service-provider.jpg,
2026/10/cyprus-vs-georgia.png.

So replacing host `stg-pbservicesge-staging.kinsta.cloud` → `pbservices.ge` fixes the images without
breaking any.

## 4. Proposed fix (not applied)

Better Search Replace is installed and **already holds exactly that pair** (search
`stg-pbservicesge-staging.kinsta.cloud`, replace `pbservices.ge`, dry run off) — yet the URLs are
still in the database, so a previous attempt either stayed a dry run or did not reach the Greenshift
CSS meta. Plan: back up, dry-run, show the affected count, then run the replace and re-check
`_gspb_post_css` and the block separately.

## Method note

The Kinsta MCP `environments.wp-cli` tool answered `NOT_FOUND: The requested environment was not
found` for both environment ids of site `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2`, and the same
`/environments/<id>/wp-cli` path returned HTTP 404 through the raw API. Evidence above was therefore
gathered over SSH to the live environment (alias `pbservicesge` → `pza-pbservicesge-live-prod`) with
read-only `wp db query` SELECTs. Worth re-testing that MCP tool separately before relying on it.
