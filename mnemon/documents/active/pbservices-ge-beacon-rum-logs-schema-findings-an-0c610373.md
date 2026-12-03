---
id: "0c610373-6850-42b8-a197-f3d43f2bccfc"
title: "pbservices.ge beacon RUM logs — schema, findings, and report-section proposal (Nov 2026)"
description: "The fralenuvole beacon TSV logs: remote location and column schema, the real-user page-load analysis method, measured findings (Russia 68% incomplete / 56s p90), cross-referencing limits, and the proposal for a new performance-report section."
status: "active"
created_at: "2026-11-14T13:39:30.037Z"
updated_at: "2026-11-14T13:39:30.037Z"
content_hash: "ace52c75223aad35c435cda049acc9350cffa58284057d4511f6a39c6a20191e"
source_paths:
  []
session_ids:
  - "b20f1069-982b-4501-80ac-fdb9b9e3d680"
memory_body_ids:
  []
---

# pbservices.ge beacon RUM logs (Custom Beacon Debugger)

Investigation of the `beacon-*.tsv` files on Kinsta live prod (12–14 Nov 2026), answering whether
they can become a new section of the kinsta-logs performance report and how. Related record (report
builder map + invariants): `2e6e0f6f-284d-4e0a-a2dc-586b14c8842e`.

## Where the data lives
- Remote path: `/www/pbservicesge_706/wp-content/uploads/fralenuvole/logs/beacon-YYYY-MM-DD.tsv`
  (web-root-relative `/wp-content/uploads/fralenuvole/logs/`). One file per day; also a `js/` sibling
  of `frl-wsf-footer-<hash>.js` WS Form bundles — not the beacon data.
- Access: via the Kinsta SSH method already saved in runtime memory (live prod port 51137, staging 27571).
- The files are the "Custom Beacon Debugger" output referenced as finding #29 in the report.

## Schema (TSV)
`time_utc  event  view_id  country  browser  mobile  from_ad_click  network_estimate  ms_since_page_open  html_complete  path  ip  user_agent  ga_client_id  clarity_user_id  reference_id`

- One page view emits a `started` + `finished` pair; `hidden` / `abandoned` mean the load never completed.
- `ms_since_page_open` = browser-measured page-open → HTML-complete time. It is **not** LCP/INP/CLS —
  it complements Chrome UX Report, does not replace it.
- `ga_client_id` + `clarity_user_id` make future joins possible.

## Analysis method (reusable)
1. Bot-filter first: ~17% of `finished` events are bots (Bingbot, curl) — exclude before any metric.
2. Use median/p90, never the mean (one stalled view hit 743 s).
3. Per-page stats need a min-view floor (3 views used) — per-path samples are thin.

## Measured findings (3 files, 4,457 rows, 12–14 Nov 2026)
- Real-browser page-open (n=1,727 finished, bots removed): median **1.39 s**, p75 2.8 s, p90 **5.34 s**,
  p95 7.40 s.
- Device split: mobile 814 / desktop 913. Mobile p50/p90 1358/3893 ms; desktop 1434/6129 ms.
- `from_ad_click` = 423 views (24% of real views) — the paid-traffic slice that feeds finding #19.
- Slowest pages (median, min 3 views): `/zh/blog/company-registration-zh/` 8.8 s,
  `/zh/blog/apartment-prices-georgia-tbilisi-batumi-zh/` 8.0 s (8 views),
  `/ru/uslugi/nalogovoe-rezidentstvo-gruzii/` 6.6 s.
- Incomplete loads (`hidden` + `abandoned`) ≈ 148 views (~6–7% of views).

### Country pattern (the headline)
| country | finished | p50 ms | p90 ms | incomplete % |
|---|---|---|---|---|
| GE | 744 | 998 | 2898 | 2.5% |
| US | 167 | 3639 | 8969 | 1.2% |
| GB | 49 | 1494 | 7259 | 5.8% |
| **RU** | **45** | **1466** | **56139** | **67.9%** |
| NL | 45 | 1092 | 3221 | 10.0% |
| BY | 41 | 1029 | 5358 | 10.9% |

Russia is the outlier: 68% of Russian views never finished and its p90 is 56 s — a measured, dated
confirmation of the constant-throttle complaint already logged as finding #29. BY and NL also show
elevated incompletes (11% / 10%) on mostly-mobile traffic.

## Cross-referencing limits
- **JS errors:** not in the beacon today. Extendable with a `window.onerror` / `unhandledrejection`
  beacon (small plugin change) to correlate "JS errors" vs slow/incomplete per page.
- **Form submissions:** GA4 Data API returns aggregates, not per-`ga_client_id` rows, so a true
  "slow → no submission" join is not possible via that API. Feasible proxies: form-page slow/incomplete
  by path, the access-log `form-rest-fallback` signal, and `clarity_user_id` → Microsoft Clarity replays.

## Proposal for the report (awaiting owner approval — nothing built yet)
New section "Real-user page load":
1. Tile row (median, p90, slowest page, % over 3 s) + a slowest-pages table (min 3 views, sorted by median).
2. Split mobile vs desktop and ad-click vs organic.
3. An "incomplete loads" figure paired with slow pages (slow pages should show higher abandonment).
4. Reuse the access-log bot taxonomy so RUM numbers are real browsers only, consistent with the report.
5. One sentence pairing with CrUX (origin LCP vs beacon median page-open).
6. Integration: pull `beacon-*.tsv` in the gather step (SSH or URL), parse in a new `beacon_analyze.py`,
   emit a `beacon_context` that the builder renders.
