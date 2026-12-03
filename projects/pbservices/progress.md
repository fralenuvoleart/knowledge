# Project Progress

Dated, newest first. One entry per decision worth remembering — not per commit.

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
