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
- [x] [automations] Wire `seo-analysis` to read `~/code/knowledge/sites/<site>.md` — completed 2026-12-22 in Consolidation Phase 3 (`domain/seo_contracts.py::load_site_kb`)
- [ ] [fralenuvole] Apply deep-audit fixes in 5 batches per `fralenuvole/plans/audit-handover-2026-11-28.md` (Batch 1 = C1 anonymous `?frlmode=migrate`, H1 upgrade migrations on deploy) — trigger: Batch 1 now; next batch after the previous one passes `check.sh`
- [ ] [automations] Harden reporting skills to golden standard in 5 batches per `specs/reporting-hardening-handover.md` (audit `docs/audit-reporting-skills-2026-11-28.md`; Batch 1 = F1 "Early figures" never clears, gate portable, dead code) — trigger: Batch 1 now; Batches 2–5 each after its spec is approved and the previous batch passes `check.sh`
- [x] [lead-investigation] Tighten rendered prose/tables (P1/P5/L7) and flip `render_report.export_pdf(..., strict=True)` under `narrative` profile — trigger: next `lead-investigation` run or maintenance pass
- [x] [report-export] Add native `bridge` (stacked lead/revenue waterfall) chart type to `themes/report.typ` + `md_charts.py` (distinct from CWV timing `waterfall`) — completed 2026-12-22 in Consolidation Phase 1 (`charts.typ`, `md_charts.py`, `export_pdf.py`, `references/charts.md`)
- [ ] [lead-investigation] Evaluate local SQLite/DuckDB per-run raw warehouse (replacing fixed JSON slices for instant multi-dimension SQL slicing) — trigger: when expanding `/lead-investigation` beyond `pbservices.ge` to multiple client sites
- [x] [automations] Add optional Semrush CSV drop-in loader (`~/Documents/Reports/<site>/semrush/`) to `seo-analysis` (Position Tracking, Keyword Gap, Backlink Gap, AI Prompt Tracking) — completed 2026-12-22 in Consolidation Phase 3 (`ingest/semrush_ingest.py`)
- [ ] [pbservices] Fix `/services/payment-service-provider-license/` body copy state fee (`10,000 GEL` Payment System Operator fee → `5,000 GEL` Payment Service Provider registration fee under Art. 7 of the Law on Registration Fees, matching the pricing card and master price sheet) — trigger: next EN YMYL/service copy pass
- [ ] [pbservices] Capture `utm_content` (and `utm_term`) in the WordPress RUM beacon alongside `utm_campaign` so `website-analysis` can drill down from failing campaigns to individual ad creatives — trigger: next `pbservices` beacon release or ad-creative failure investigation
- [x] [automations] Phase 6 adoption (`seo-analysis`): replace raw `"to assign"` / owner checks in `build_seo_report.py` & `seo_appendix.py` with `report-engine/scripts/memory.py`, add `contract.check_types` in `plugin.py`, and migrate section wiring / focus to `sections.py`, `focus_bundle.py`, and `meaning.select_archetype` — trigger: next `seo-analysis` maintenance or refactor pass
- [x] [automations] Phase 6 adoption (`lead-investigation`): adopt `contract.check_types`, `memory` (`PRIO_STATUS` / `is_closed` / `is_unowned`), `sections.SectionRegistry`, and `meaning.select_archetype` in `plugin.py` / `findings.py` / `render_report.py` where applicable — trigger: next `lead-investigation` maintenance pass
- [x] [automations] Round `leads_words()` range bounds in `website-analysis` to whole numbers (completed `57910eb`; spaced-key `PLACEHOLDER` completed `cc39c23`) — trigger: next `website-analysis` presentation polish pass
- [x] [website-analysis] Page-1 fresh-context review blockers on 20 Dec rebuild: align `02 Top Actions` ordering (`P0`→`P1`→`P2`), unify `Main content` label, drop `(cohort rate)` method tag, round range bounds, and gate `about` vs `up to` contradiction (completed `57910eb`) — trigger: next `website-analysis` page-1 polish pass
- [ ] [report-engine] Make `antifatigue.memory_stubs` `angle_hint` strings and `prose_review.py` `prose_for_review.py` hint fully domain-neutral — trigger: next `report-engine` polish pass
- [2026-12-22] data-engine `core_io.py` fails on search-console-mcp v2.1.4 responses: server appends a "[SYSTEM NOTICE: newer version…]" line after the JSON, so `seo-post-optimize` pipeline step `page_queries` breaks (fix: strip trailing non-JSON, or update to v2.1.5).
