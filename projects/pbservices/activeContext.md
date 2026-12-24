# Active Context

**As of 2026-12-24**

## Active Strategy — Holistic 2026 SEO/GEO Strategy for pbservices.ge - EN (LOCKED)

- **Master Strategy & Execution Tracker (Source of Truth):** `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/Holistic-2026-SEO-GEO-Strategy-pbservices.ge-EN.md`
- **Owner Summary (1–2 page PDF + MD):** `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/Summary-SEO-GEO-Strategy-pbservices.ge-EN.pdf`
- **Live Task & KPI Tracker (Google Sheet):** `https://docs.google.com/spreadsheets/d/1AWvV2TcWOV33EZOkvPc_VLA9BWWDPeB1ogC-lX10fjk/edit` (tabs: `SEO Tasks`, `GEO Tasks`, `Scored Posts`, `Optimized Posts`, `SEO KPIs`, `SEO Tasks - 2. Wave`)
- **Semrush Setup & Baseline Exports:** `~/code/knowledge/projects/pbservices/semrush.md` (raw CSV drop-ins under `~/Documents/Reports/pbservices.ge/semrush/`)
- **Frozen Baseline, Findings & Adversarial Log:** `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/baseline/` (`BASELINE.md`, `FINDINGS.md`, `ADVERSARIAL_AUDIT.md`)
- **Completed Live Baseline:**
  - **EN SEO/GEO Sprint + Waves 1–3 (`2026-12-07`–`2026-12-16`):** Core `13/13` tasks, `M3`/`M4`, `C1` (ruled out), `C2`, `R1`, `W1–W4`, `P4` (`O2`/`M6`), and `P2` (5 Wave 3 services).
  - **Pricing & HR Guides (`2026-12-17`–`2026-12-18`):** `P3`/`G01` transparent ACPT EUR/GEL pricing + `OfferCatalog` JSON-LD across `25/25` EN services (`44/44` offers); `G06` 4-way Georgia hiring-model comparison guide (`42476`), HR Outsourcing refresh (`21885`), and `fralenuvole` CTA cluster (`c6ab516`).
  - **Wave 2 SEO/GEO Recheck (`2026-12-22`, `SEO Tasks - 2. Wave`):** **`41 / 42` (`97.6%`) Done live** across Batches 1–4 (17 EN service pages, 19 EN commercial blogs, Phase 1C hygiene blockers, approved nits, and `W2-43` in `fralenuvole`).
  - **`GEO Tasks`:** `6 / 8` Live (`G01–G04`, `G06`, `G08`); only `G05` and `G07` remain Open.
- **Open Next (EN SEO/GEO):**
  - **`P5` / `W2-13`:** `/services/wedding-tbilisi-georgia/` (ID `41923`) — standalone pricing (ACPT EUR/GEL vs. legacy USD cards), meta description, and title/prose alignment.
  - **`O1` + `G05`:** Off-Site Authority (`+15` verified GBP reviews + `8–10` backlink-gap placements + client-archetype review snippets on W1–W4 service pages).
  - **`G07` (Backlog):** Ungated "PB Services vs. Big Four / Relocation Firms" comparison & 3 vertical audience hubs (IT/Nomads, SMEs, Investors).
  - **New Homepage Draft (`/homestory/`, reviewed `2026-12-19`):** Pre-launch items: remove `noindex`, set live SEO title/meta, replace 3 placeholder Q&A videos with Rati's final recordings, set headings/`strong` to `font-weight: 500–600`, optionally make full "Who we support" cards clickable & soften 4-step scroll-reveal delay, and annotate launch date in GA4/GSC.
  - **Later Backlog:** RU/AR/ZH SEO rollout, HTML trim.

## Active Lead Investigation (Updated 2026-12-14)

- **Single Source of Truth & Handoff:** `~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.md` (`BASELINE.2026-11-30.md` merged & retired `2026-12-14`; v3 skill spec: `SPECS.md`, `165/165` tests `ALL GREEN` in `~/code/automations`).
- **Latest Deliverable Report & Raw Snapshots:** `~/Documents/Reports/pbservices.ge/lead-investigation/MD/lead_investigation_20261214.md` (+ `PDF/lead_investigation_20261214.pdf`) and `audit_20261214/` (full Monday w/ `countryShortName`, Respond.io, GA4 form audit, WS Form live DB, Yandex agency `.xlsx`, GSC/Ads pulls, and rescued Dec 8 lead `#855`).
- **Current Status:** Reconciled across all 9 live systems + Aimers Google Ads & Yandex Direct agency reports:
  - **Customer Webforms (`-28.9%`, `16.26 → 11.56/d` across `Aug 1–Oct 21` vs `Oct 22–Dec 12`, excl. `@pbservices.ge`):** `95.3%` external traffic drop (`Google Organic -36.6%` [`30.5%` share, Nov 10–24 Core Update `-58.0%` GSC clicks], `Yandex Ads -37.1%` [`19.5%`, clicks `-44.5%` while form CVR jumped `+58.8%`], `Google Ads -14.0%` [`18.0%`, clicks `-20.2%` while click→Monday WF CVR rose `+8.6%`], `AI/Referrals/Yandex Org. -51.3%` [`20.2%`], `Direct -19.0%` [`7.0%`]) + `4.7%` end of office homepage batch pastes. First-week `Oct 22–28` `-51.5%` cliff was `66.2%` an unspotted **Oct 24–27 Google Ads blackout** (`+75.1%` rebound to `16.00/d` on `Oct 29–31`); early-Dec `-18.7%` dip (`12.30 → 10.00/d`) is **Dec 1–14 Google Ads `-32.6%` Legal spend / `-30.7%` clicks** (disapproved ads + `-47.7%` `Europe+Asia+ME` spend).
  - **Social CTAs & Disproved Form/Flag Bugs:** Website GA4 button users dropped in lockstep (`WA -28.0%`, `TG -39.8%`); Monday TG `+35.6%` was an Oct 1–14 Respond.io outage + `@pbservices.ge` proxy logging + Dec 1 backfill artifact (real active-day Respond.io TG `-34.3%`; WA `-13.0%` cushioned by Paid Ads' `6:1` form preference & off-site chats). GA4 `form_start` (`-2.9%`) is synthetic `populateFormFields()` script noise (International GA4 completion flat `+0.6%`); Monday phone flags (`50.4% → 0.2%`) vanished across WhatsApp (`50.2% → 0.0%`) and Webforms together when Monday UI triage clicks ended `Oct 20 06:11 UTC`; 33d RUM shows `82.0%` submit success (`84.0%` International) and `10` lost phone blocks (`0.30/d`, `7` intl = `~6/mo`). Live Form 12 `E164` + `Validate Number` restored + `Hide Form When Shown` enabled (`2026-12-14`).
- **Open Next:** (1) Confirm Dec Google Ads `-32.6%` spend / disapproved ads recovery & post-Nov-19 Yandex `118620449` geo check; (2) deploy `fralenuvole` `5fb3227` RU/AR/ZH phone-error translations + Kinsta cache purge + Polylang strings; (3) run end-of-Dec v3.1 `lead-investigation` to measure post-Wave-1/2 organic & paid recovery; (4) confirm outreach on rescued Dec 8 lead `#855`.

## Running by itself

- **Daily 08:30** — Kinsta log report for the live environment.
- **Monday 08:30** — the weekly SEO brief, which merges the latest actions across reports.

## Where things stand

- Reports live under `~/Documents/Reports/pbservices.ge/`; the Kinsta run history (145 runs) was migrated
  there on 2026-11-04, with the old `~/Downloads/kinsta-logs` retired.
- The repository has a written contract (`AGENTS.md`) since 2026-11-05, the last one that had none.
- The SFTP credential is no longer tracked; the file remains on disk and is ignored by git.

## Open questions

- The Kinsta log report and the technical SEO report can both describe crawl behaviour. A pointer was
  added so the technical report cites the log evidence instead of re-deriving it; the deeper handoff is
  deliberately deferred.
