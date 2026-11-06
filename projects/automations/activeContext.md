# Active Context — automations

**2026-11-06**

## Where it stands

- 16 Agent Skills in `.agents/skills/`: 13 `seo-*` reports, plus `kinsta-logs`, `report-export`, `web-to-pdf`.
- Only two run on their own: the Kinsta log report daily at 08:30 and the SEO brief on Mondays.
  The other 14 have never produced a report.
- The gate is `bash seo/check.sh` — it must print `ALL GREEN`, and it runs on every commit touching
  `seo/` or `.agents/skills/`.
- `pbservices.ge` is the only site with a report profile.

## Open

- **API keys**: rotation declined by the owner (2026-11-02). The keys live in the git-ignored `.mcp.json`
  and the risk is accepted — do not re-raise unless the exposure changes.
- **DataForSEO**: not connected, so `seo-backlink-check` cannot run and the SERP/competitor sections are
  unavailable. Connecting it needs the server in `.mcp.json` plus `servers.dataforseo.configured` in
  `seo/capabilities.json`, then `serp_locations` in the site profile.
- **Other sites**: `pbproperty.ge`, `pbnova.com` and `pbserver.kinsta.cloud` have no site profile.
- **Search Console bulk export to BigQuery**: owner decision pending; it would be the only route to
  history beyond 16 months, and it starts when enabled — no backfill.
- **SEO sheet Apps Script**: should read `seo/config/rules/pbservices.ge.json`; needs the script code.
- **Google Business Profile**: not connected, so map-pack analysis in `seo-audit` is unavailable.
- **Tavily schema cache**: run `python3 seo/mcp_client.py tavily` locally so `--validate-cached` covers
  `web.*`.
- **Kinsta log report vs technical report**: both describe crawl evidence; the deeper handoff is
  deferred until a client receives both.
