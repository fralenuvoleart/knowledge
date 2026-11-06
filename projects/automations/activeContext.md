# Active Context — automations

**2026-11-06**

## Where it stands

- 16 Agent Skills in `.agents/skills/`: 13 `seo-*` reports, plus `kinsta-logs`, `report-export`, `web-to-pdf`.
- Only two run on their own: the Kinsta log report daily at 08:30 and the SEO brief on Mondays.
  The other 14 have never produced a report.
- The gate is `bash seo/check.sh` — it must print `ALL GREEN`, and it runs on every commit touching
  `seo/` or `.agents/skills/`.

## Open

- `pbservices.ge` is the only site with a report profile; `pbproperty.ge`, `pbnova.com` and
  `pbserver.kinsta.cloud` have none.
- DataForSEO is not configured, so `seo-backlink-check` cannot run.
- The Kinsta log report and the technical SEO report still describe crawl evidence from different
  directions; the deeper handoff is deliberately deferred until a client receives both.
