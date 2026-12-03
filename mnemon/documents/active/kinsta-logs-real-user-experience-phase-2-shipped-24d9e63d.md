---
id: "24d9e63d-3a99-46de-98de-c640c6602d17"
title: "kinsta-logs Real User Experience — Phase 2 shipped: Web Vitals, bot filter, beacon.on fallback (Nov 2026)"
description: "Phase 2 implementation handoff for the kinsta-logs beacon RUM: plugin Web Vitals + stack traces, receiver bot filter, beacon.on fallback decision, backward-compatible reader, and remaining metric roadmap."
status: "active"
created_at: "2026-11-16T13:00:48.040Z"
updated_at: "2026-11-16T13:00:48.040Z"
content_hash: "65ad5a877c7c73861ce1f12f8d29b18f883180f8bab4f219f1af746c721fbacb"
source_paths:
  []
session_ids:
  - "88766158-f0cb-4464-a776-0b8f5ae3e4fc"
memory_body_ids:
  []
---

# kinsta-logs RUM — Phase 2 shipped (Nov 2026)

Follow-up to Phase 1 (`cb71fe5e-22ae-4743-8fe6-5a61a1536bc2`). Plugin-side Web Vitals, the bot filter, and the RUM-section fallback are implemented and validated (`syntax ok`, `fallback ok`, tests ALL GREEN, report built with LCP/CLS/INP showing "—" until the plugin deploys).

## Fallback decision: `beacon.on` marker, not "last log > 2 days"
- The plugin deletes the `beacon.on` marker file the moment the RUM option turns off, so its absence is authoritative.
- `perf_exec.py:rum_section()` returns `""` (section hidden entirely, not even "not available") when `depth.rum_enabled` is false; with the marker present but no rows it renders "not available — no beacon rows in this window."
- Rejected alternative (2-day staleness): lies for low-traffic sites, and stale files persist after logging is turned off. The marker is one tiny file fetched with the beacon files — no extra round-trip, no date math, no performance cost.

## Plugin changes (fralenuvole repo, `core/debugger/rum/`)
- `rum.php` inline beacon: grew ~1.9 KB → ~2.5 KB, still inside the first-16 KB budget.
- JS error stack traces added; message-less errors are no longer skipped.
- LCP / CLS / INP captured via `PerformanceObserver`, sent once on page leave.
- `rum-receiver.php` is standalone PHP (no WordPress load), a few ms per hit.
- Receiver gained 4 columns appended at the end: `stack`, `lcp`, `cls`, `inp` — appended so old files stay valid.
- Bot filter added in the receiver, after the event check and before any disk write: rejects requests whose user-agent declares a bot (bingbot, Sogou, Yandex render, facebookexternalhit, etc.). Crawlers run JS and were ~13% of beacon views (244 events in one window; bingbot dominant at 613).

## Reader (kinsta-logs repo)
- `rum.py` `COLS` extended with the 4 new columns; `csv.DictReader` reads each file's own header, so past logs without the new columns read fine and missing values render "—".
- JavaScript errors card now shows "N (x%)" with driver "Out of Y page views (admin and bots excluded)". Bot filtering is user-agent based and approximate — headless-Chrome bots can slip through.
- Performance: bot rejection is the cheapest possible exit and roughly cancels the extra vitals hit per view; total cost ~neutral.

## Remaining high-value metrics (ranked, owner-aware)
1. **Page type** (reader-side only, highest value) — classify the beacon `path` with the existing page-types config to get per-page RUM instead of one overall number.
2. **FCP** — one more observer, complements LCP (first paint vs largest content).
3. **Traffic source** — store `utm_source`; the beacon only has yes/no `from_ad_click`.
4. **Viewport width / device tier** — finer than the current phone/not-phone split.

Owner confirmed the bot filter; recommendation is to implement page type next (no plugin change needed).
