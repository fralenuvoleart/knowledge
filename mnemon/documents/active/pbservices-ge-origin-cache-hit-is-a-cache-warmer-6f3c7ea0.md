---
id: "6f3c7ea0-c5ca-453a-951b-fabcb19deb8d"
title: "pbservices.ge origin cache HIT is a cache-warmer artefact — measured (2 Dec 2026)"
description: "Why pbservices.ge origin cache HIT fell to 48.7 % on 2 Dec 2026 (Sevalla warmer caused 75.7 % of origin misses), how to read HIT in future reports, and the three website-analysis build defects fixed that day."
status: "active"
created_at: "2026-12-03T04:55:46.853Z"
updated_at: "2026-12-03T04:55:46.853Z"
content_hash: "b76c4da0b4e0e0dcf8bbbae4c9e3407b52f588dbf41755ef36a4d34a0412ff83"
source_paths:
  []
session_ids:
  - "e52e9f2f-8889-4bdb-8e79-46b2abdfce8b"
memory_body_ids:
  []
---

# pbservices.ge — a low origin cache HIT does not mean visitors are served uncached

Established 2 Dec 2026 while building the daily website-analysis report (run
`live-2026-12-03_043442`, build `ebee0577`). Same site and cache layer as
[the gclid edge-key investigation](fd04af85-be9e-47ce-9996-523367b29de2), which covers edge keying rather
than origin HIT rate.

## The reading that was wrong

The report's page-1 tiles showed origin cache HIT at **48.7 %**, down from 84.9 % (−36.2 pts), which
naturally reads as "visitors are now hitting an uncached site". Joining the access log with the cache
log showed it is mostly self-inflicted:

| Evidence | Value |
|---|---|
| Sevalla cache-warmer requests, 2 Dec | 10,862 over 673 URLs (≈16 passes per URL per day) |
| Origin cache misses that day | 8,051 |
| Misses from the warmer's single IP | 6,092 → **75.7 %** |
| Server 95 % build time, same day | 0.9 s (down 0.2 s) |
| Pages over 3 s | 0 |

So the HIT drop came with no slowdown and no rise in visitor-visible failure. The warmer re-fetches the
same 673 URLs on a short cycle; each pass that lands after the origin object expires counts as a miss
and re-builds a page nobody asked for.

## Rule for future pbservices.ge reports

- Treat origin cache HIT as a **warmer-sensitive** number. Before calling a drop a visitor problem,
  split origin misses by client IP and check whether one warmer IP dominates them.
- A HIT near 50 % on this site is consistent with a healthy visitor experience; the visitor-facing
  signals to trust instead are server 95 % build time, pages over 3 s, RUM delivery, and unfinished-load
  rate.
- The derived action is to cut the warmer's repeat passes over the same URLs (flagged "needs decision",
  unowned as of 2 Dec), not to change caching for visitors.
- Proposed one-line addendum to `~/code/knowledge/sites/pbservices.ge.md` was offered to the owner and
  **not yet approved** — the site knowledge file was left untouched.

## Incidental build defects fixed in the same run

Three lines in the report build only misbehaved on days with this much server-change material, so they
had never fired before; all were fixed in `~/.dsh/skills/website-analysis/scripts/`
(`~/code/automations/.agents/skills/website-analysis/scripts/`) rather than patched in the report text,
and `bash check.sh --scope website-analysis` finished ALL GREEN:

- `server_changes_line` joined every server-change label into one 31-word semicolon line — now counts
  only, labels stay in the table.
- `clusters_text` emitted a 39-word free line instead of a lead — now one 19-word lead.
- `page_line` built a 45-word evidence sentence — now up to three short sentences.
- Missing `skillpaths` import in `perf_report.py`, which made `test_page_type_scope.py` fail with
  `ModuleNotFoundError: report_blocks`.

Run artifacts: report MD and PDF under
`~/Documents/Reports/pbservices.ge/website-analysis/` (`MD/`, `PDF/`, 18 pages).
