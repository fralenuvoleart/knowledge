# Project Progress

Dated, newest first. One entry per decision worth remembering — not per commit.

## 2026-12-22

- **Wave 2 EN SEO/GEO Recheck (`41 / 42` = `97.6%` Done live):** Completed Batches 1–4 across 17 EN service pages, 19 EN commercial blog posts, Phase 1C hygiene blockers (404/301 RU links, missing body alts, Google Docs hotlinks, deprecated `FAQPage` JSON-LD), approved nits, and `W2-43` (`fralenuvole` CTA routing for `43099`). Only `W2-13` / `P5` (`/services/wedding-tbilisi-georgia/`, ID `41923`) deferred as a standalone task.

## 2026-12-19

- **New Homepage Draft (`/homestory/`) reviewed:** Verified storytelling layout, 4-step journey (12 services), Founder Q&A, team reviews, consultation block, and 4 Featured Articles. Held behind `noindex` pending Rati's final 3 Q&A videos and launch switch.

## 2026-12-18

- **`G06` Hiring-Model Guide & HR Outsourcing refresh live:** Upgraded `/blog/how-to-hire-staff-in-georgia-remotely-without-your-own-hr-department/` (`42476`) into a 4-way hiring-model comparison guide, refreshed `/services/hr-outsourcing-georgia/` (`21885`, +2 ACPT FAQs), and added the `hr-outsourcing` post-CTA cluster in `fralenuvole` (`c6ab516`).

## 2026-12-17

- **`P3` / `G01` transparent ACPT service pricing live (`25 / 25` EN services, `44 / 44` offers):** Published EUR starting prices with live NBG nearest-10 GEL conversion, verified statutory state fees, explicit billing scope lines, synced pricing pattern (`45364`), and full `OfferCatalog` JSON-LD (`fralenuvole` `60dc9af`).

## 2026-12-14

- **Independent adversarial lead & webform reconciliation (`Aug 1 – Dec 14, 2026`):** Cross-audited internal findings, external consultant review, owner feedback, all 9 live telemetry/CRM sources, Aimers Google Ads (`reports.aimers.io`), and Yandex Direct (`yandex_agency_report_20261119.xlsx`). Proved `95.3%` of the `-28.9%` customer webform decline (`16.26 → 11.56/d`, excl. `@pbservices.ge`) came from external traffic (`Google Organic -36.6%` / `30.5%` share, `Yandex Ads -37.1%` / `19.5%` while CVR jumped `+58.8%`, `Google Ads -14.0%` / `18.0%` while CVR rose `+8.6%`, `AI/Referrals/Yandex Org. -51.3%` / `20.2%`, `Direct -19.0%` / `7.0%`) and `4.7%` from ended office homepage batch pastes — with `Oct 22–28` (`-51.5%`) explained `66.2%` by an unspotted **Oct 24–27 Google Ads spend blackout** (`+75.1%` rebound on `Oct 29–31`) and `Dec 1–12` (`10.00/d`) explained by **Dec 1–14 Google Ads `-32.6%` Legal spend / `-30.7%` clicks**. Proved website GA4 social button users fell in lockstep (`WA -28.0%`, `TG -39.8%`, real Respond.io active-day TG `-34.3%`); traced GA4 `form_start` (`-2.9%`) to synthetic `populateFormFields()` events (`+0.6%` flat International GA4 completion) and Monday's missing phone flags (`50.4% → 0.2%` across WhatsApp & Webforms alike) to Monday UI triage clicks ending `Oct 20 06:11 UTC`. Consolidated single source of truth in `~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.md` (retiring `BASELINE.2026-11-30.md` and obsolete Nov 11–23 mnemon drafts) and published `~/Documents/Reports/pbservices.ge/lead-investigation/{MD,PDF}/lead_investigation_20261214.{md,pdf}`.
- **Live Form 12 (`pbservices.ge`) UX, Integrately verification & phone restoration:** Verified all 3 Integrately webhook flows (`Dec 1–13`: `98.7%` WA, `100.0%` TG, steady `84.6%` `Monday_WF ÷ wp_wsf_form_stat`, authenticated `elene@pbservices.ge` FluentSMTP alerts, and rescued 1 isolated Dec 8 webhook drop `#855` at `audit_20261214/lost_lead_855_20261208.json`). Reverted Dec 13's live removal of `Validate Number` and `Return Format = E164` (`2026-12-14 02:09 UTC`, after bare foreign numbers like `#903` were misguessed as US `+1` and rejected by Respond.io; 33d RUM confirmed `82.0%` submit success and only `10` lost phone blocks = `0.30/d`), enabled `Hide Form When Shown` on submit, and committed RU/AR/ZH `intl_tel_input_label_*` translations (`5fb3227` in `fralenuvole`, ready for live deploy).

## 2026-12-01

- Completed full independent EN SEO audit (GSC, GA4, Google Ads, Keyword Planner, Google Trends, Monday.com, live 689-URL hreflang/canonical/404 crawl, PSI, `fralenuvole` RUM) and red-team adversarial verification.
- Froze post-adversarial baseline at `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/baseline/BASELINE.md`.
- Locked **Holistic 2026 SEO/GEO Strategy for pbservices.ge - EN** (3-week sprint, on-page/schema GEO integrated) at `~/Documents/Reports/pbservices.ge/seo-strategy-2026-12/Holistic-2026-SEO-GEO-Strategy-pbservices.ge-EN.md` + 1–2 page Owner PDF (`Summary-SEO-GEO-Strategy-pbservices.ge-EN.pdf`).

## 2026-11-05

- Added `AGENTS.md` — the repository's first written contract: what is tracked, what is never committed,
  how a change reaches the site.
- Stopped tracking `.vscode/sftp.json` (it held the live FTP password). The file stays on disk, git
  ignores it; history was rewritten so no commit contains it.
- Removed a dead `backup` remote pointing at a deleted directory.
- Two scheduled reports created: the daily Kinsta log report and the weekly SEO brief.

## 2026-11-04

- Report output unified under `~/Documents/Reports/<site>/`; 145 Kinsta runs migrated, nothing lost.
- Raw log copies under the reports folder removed; the run directories are the record.
