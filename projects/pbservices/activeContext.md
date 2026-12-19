# Active Context

**As of 2026-12-14**

## Active Strategy — Holistic 2026 SEO/GEO Strategy for pbservices.ge - EN (LOCKED)

- **Master Strategy & Execution Tracker (Source of Truth):** `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/Holistic-2026-SEO-GEO-Strategy-pbservices.ge-EN.md`
- **Owner Summary (1–2 page PDF + MD):** `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/Summary-SEO-GEO-Strategy-pbservices.ge-EN.pdf`
- **Live Task & KPI Tracker (Google Sheet):** `https://docs.google.com/spreadsheets/d/1AWvV2TcWOV33EZOkvPc_VLA9BWWDPeB1ogC-lX10fjk/edit` (tabs: `SEO Tasks`, `GEO Tasks`, `SEO KPIs`, `Scored Posts`)
- **Semrush Setup & Baseline Exports:** `~/code/knowledge/projects/pbservices/semrush.md` (raw CSV drop-ins under `~/Documents/Reports/pbservices.ge/semrush/`)
- **Frozen Baseline, Findings & Adversarial Log:** `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/baseline/` (`BASELINE.md`, `FINDINGS.md`, `ADVERSARIAL_AUDIT.md`)
- **Decision:** On-page/schema/entity **GEO is integrated inside the 3-week SEO sprint** (single edit pass per page); AI citation tracking (`20` prompts × `3+` runs/engine) launches in Week 3; strictly off-site authority (`+15` GBP reviews + `10` directory/article placements) runs **last**, after all on-site work finishes.
- **Current Status:** **`13 / 13` core tasks Done (`100.0%`), plus `M3`/`M4` Closed, `C1` Closed/Ruled Out (`2026-12-07`), `C2` Done live (`2026-12-08`), `R1` Done (`2026-12-08`), `W1` & `W2` Done live (`2026-12-08`), `W3` Done live (`2026-12-10`), `W4` Done live (`2026-12-11`, both Work Permit & Visa/Residency services), Backlog `P4` Done (`O2` & `M6` Done), and Backlog `P2` Done live (`2026-12-16`, all 5/5 Wave 3 service pages: Tax Residency, Apostille, Crypto License, Accounting, Legal Services)** — the entire 3-week EN SEO/GEO sprint plus Wave 3 is complete. **`GEO Tasks`** holds `G01–G08` (`4 / 8` Fixed: `G03` via `C2`, `G02`/`G04`/`G08` across `W1–W4`; `G01` pricing skipped per owner; `G05` awaits `O1` GBP reviews; `G06–G07` in Backlog). Off-site authority (`O1`), Work Permit net-new legal tables (`P1`), HTML trim, and RU/AR/ZH SEO sit in `Backlog`.

## Active Lead Investigation (Updated 2026-12-14)

- **Single Source of Truth & Handoff:** `~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.md` (`BASELINE.2026-11-30.md` merged & retired `2026-12-14`; v3 skill spec: `SPECS.md`, `165/165` tests `ALL GREEN` in `~/code/automations`).
- **Latest Deliverable Report & Raw Snapshots:** `~/Documents/Reports/pbservices.ge/lead-investigation/MD/lead_investigation_20261214.md` (+ `PDF/lead_investigation_20261214.pdf`) and `audit_20261214/` (full Monday w/ `countryShortName`, Respond.io, GA4 form audit, WS Form live DB, Yandex agency `.xlsx`, GSC/Ads pulls, and rescued Dec 8 lead `#855`).
- **Current Status:** Reconciled across all 9 live systems + Aimers Google Ads & Yandex Direct agency reports:
  - **Customer Webforms (`-28.9%`, `16.26 → 11.56/d` across `Aug 1–Oct 21` vs `Oct 22–Dec 12`, excl. `@pbservices.ge`):** `95.3%` external traffic drop (`Google Organic -36.6%` [`30.5%` share, Nov 10–24 Core Update `-58.0%` GSC clicks], `Yandex Ads -37.1%` [`19.5%`, clicks `-44.5%` while form CVR jumped `+58.8%`], `Google Ads -14.0%` [`18.0%`, clicks `-20.2%` while click→Monday WF CVR rose `+8.6%`], `AI/Referrals/Yandex Org. -51.3%` [`20.2%`], `Direct -19.0%` [`7.0%`]) + `4.7%` end of office homepage batch pastes. First-week `Oct 22–28` `-51.5%` cliff was `66.2%` an unspotted **Oct 24–27 Google Ads blackout** (`+75.1%` rebound to `16.00/d` on `Oct 29–31`); early-Dec `-18.7%` dip (`12.30 → 10.00/d`) is **Dec 1–14 Google Ads `-32.6%` Legal spend / `-30.7%` clicks** (disapproved ads + `-47.7%` `Europe+Asia+ME` spend).
  - **Social CTAs & Disproved Form/Flag Bugs:** Website GA4 button users dropped in lockstep (`WA -28.0%`, `TG -39.8%`); Monday TG `+35.6%` was an Oct 1–14 Respond.io outage + `@pbservices.ge` proxy logging + Dec 1 backfill artifact (real active-day Respond.io TG `-34.3%`; WA `-13.0%` cushioned by Paid Ads' `6:1` form preference & off-site chats). GA4 `form_start` (`-2.9%`) is synthetic `populateFormFields()` script noise (International GA4 completion flat `+0.6%`); Monday phone flags (`50.4% → 0.2%`) vanished across WhatsApp (`50.2% → 0.0%`) and Webforms together when Monday UI triage clicks ended `Oct 20 06:11 UTC`; 33d RUM shows `82.0%` submit success (`84.0%` International) and `10` lost phone blocks (`0.30/d`, `7` intl = `~6/mo`). Live Form 12 `E164` + `Validate Number` restored + `Hide Form When Shown` enabled (`2026-12-14`).
- **Open Next:** (1) Restore Dec Google Ads `-32.6%` spend / disapproved ads & check Yandex `118620449` geo exclusions; (2) deploy `fralenuvole` `5fb3227` RU/AR/ZH phone-error translations + Kinsta cache purge + Polylang strings; (3) refine `metrics.py` rapid homepage batch-paste / `@pbservices.ge` proxy handling & run end-of-Dec v3 `lead-investigation`; (4) confirm outreach on rescued Dec 8 lead `#855`.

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
