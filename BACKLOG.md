# Backlog (Parking Lot)

One place for non-blocking ideas, deferred polish, and mid-flight discoveries across all projects.

**Rules:**
- One line per item: `- [ ] [project] <short item> — trigger: <when it is allowed to leave the backlog>`
- Do not fix parked items during an unrelated batch. Finish and commit/deploy the current slice first.
- Review once a week; delete anything that no longer matters.

## Items

- [ ] [automations] Decide on Search Console bulk export to BigQuery (for >16-month history; no backfill) — trigger: next monthly SEO review
- [ ] [automations] Connect DataForSEO or Bright Data MCP (`serp_locations` + `.agents/skills/data-engine/capabilities.json`) and Google Business Profile — trigger: when SERP/competitor or map-pack sections are needed
- [ ] [automations] Reconcile real-user speed source (Search Console CWV vs. PageSpeed CrUX, Q1) and add `PAGESPEED_API_KEY` / report logo / Sheet *Fixed on* column — trigger: next `website-analysis` maintenance window
- [ ] [automations] Wire SEO Sheet Apps Script to read `.agents/skills/data-engine/config/rules/pbservices.ge.json` — trigger: when editing the SEO Sheet script
- [ ] [fralenuvole] Verify `wsform_external_footer` (shared hashed file) on logged-out staging with Autoptimize before enabling live — trigger: next staging deploy window
- [ ] [fralenuvole] Review and decide on live activation of `subdomain_adapter` (`ru.pbservices.ge`) — trigger: when ready to switch RU subdomain handling
- [ ] [fralenuvole] Clean up `docs/CORE-DEBUGGER.md` H1 ("Plugin Debugger") and move `FRL_MODE` section to `docs/CORE-ENVIRONMENT.md` — trigger: next doc pass on `fralenuvole`
- [ ] [report-export] Any further `report.typ` visual/spacing polish — trigger: only when a 2nd or 3rd real skill hits a layout defect
- [ ] [automations] Wire `seo-analysis` and `marketing-analysis` to read `~/code/knowledge/sites/<site>.md` — trigger: next `seo-analysis` or `marketing-analysis` maintenance pass
- [ ] [fralenuvole] Apply deep-audit fixes in 5 batches per `fralenuvole/plans/audit-handover-2026-11-28.md` (Batch 1 = C1 anonymous `?frlmode=migrate`, H1 upgrade migrations on deploy) — trigger: Batch 1 now; next batch after the previous one passes `check.sh`
- [ ] [automations] Harden reporting skills to golden standard in 5 batches per `specs/reporting-hardening-handover.md` (audit `docs/audit-reporting-skills-2026-11-28.md`; Batch 1 = F1 "Early figures" never clears, gate portable, dead code) — trigger: Batch 1 now; Batches 2–5 each after its spec is approved and the previous batch passes `check.sh`
- [x] [lead-investigation] Tighten rendered prose/tables (P1/P5/L7) and flip `render_report.export_pdf(..., strict=True)` under `narrative` profile — trigger: next `lead-investigation` run or maintenance pass
- [ ] [report-export] Add native `bridge` (stacked lead/revenue waterfall) chart type to `themes/report.typ` + `md_charts.py` (distinct from CWV timing `waterfall`) — trigger: when a 2nd skill needs a bridge chart or next `report-export` chart pass
- [ ] [lead-investigation] Evaluate local SQLite/DuckDB per-run raw warehouse (replacing fixed JSON slices for instant multi-dimension SQL slicing) — trigger: when expanding `/lead-investigation` beyond `pbservices.ge` to multiple client sites
- [ ] [automations] Add optional Semrush CSV drop-in loader (`~/Documents/Reports/pbservices.ge/semrush/`) to `data-engine` / `seo-analysis` (Position Tracking, Keyword Gap, Backlink Gap, AI Visibility) — trigger: next `seo-analysis` enhancement pass
- [ ] [pbservices] Fix `/services/payment-service-provider-license/` body copy state fee (`10,000 GEL` Payment System Operator fee → `5,000 GEL` Payment Service Provider registration fee under Art. 7 of the Law on Registration Fees, matching the pricing card and master price sheet) — trigger: next EN YMYL/service copy pass
- [ ] [pbservices] Capture `utm_content` (and `utm_term`) in the WordPress RUM beacon alongside `utm_campaign` so `website-analysis` can drill down from failing campaigns to individual ad creatives — trigger: next `pbservices` beacon release or ad-creative failure investigation
