# Backlog (Parking Lot)

One place for non-blocking ideas, deferred polish, and mid-flight discoveries across all projects.

**Rules:**
- One line per item: `- [ ] [project] <short item> — trigger: <when it is allowed to leave the backlog>`
- Do not fix parked items during an unrelated batch. Finish and commit/deploy the current slice first.
- Review once a week; delete anything that no longer matters.

## Items

- [ ] [automations] Decide on Search Console bulk export to BigQuery (for >16-month history; no backfill) — trigger: next monthly SEO review
- [ ] [automations] Connect DataForSEO or Bright Data MCP (`serp_locations` + `seo/capabilities.json`) and Google Business Profile — trigger: when SERP/competitor or map-pack sections are needed
- [ ] [automations] Reconcile real-user speed source (Search Console CWV vs. PageSpeed CrUX, Q1) and add `PAGESPEED_API_KEY` / report logo / Sheet *Fixed on* column — trigger: next `website-analysis` maintenance window
- [ ] [automations] Wire SEO Sheet Apps Script to read `seo/config/rules/pbservices.ge.json` — trigger: when editing the SEO Sheet script
- [ ] [fralenuvole] Verify `wsform_external_footer` (shared hashed file) on logged-out staging with Autoptimize before enabling live — trigger: next staging deploy window
- [ ] [fralenuvole] Review and decide on live activation of `subdomain_adapter` (`ru.pbservices.ge`) — trigger: when ready to switch RU subdomain handling
- [ ] [fralenuvole] Clean up `docs/CORE-DEBUGGER.md` H1 ("Plugin Debugger") and move `FRL_MODE` section to `docs/CORE-ENVIRONMENT.md` — trigger: next doc pass on `fralenuvole`
- [ ] [report-export] Any further `report.typ` visual/spacing polish — trigger: only when a 2nd or 3rd real skill hits a layout defect
- [ ] [automations] Wire `seo-analysis` and `marketing-analysis` to read `~/code/knowledge/sites/<site>.md` — trigger: next `seo-analysis` or `marketing-analysis` maintenance pass
