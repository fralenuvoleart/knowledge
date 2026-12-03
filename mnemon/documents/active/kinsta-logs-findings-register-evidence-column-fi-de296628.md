---
id: "de296628-165e-437c-b98a-3fe5ac724a63"
title: "kinsta-logs findings register — Evidence column filled from the 7 Nov 2026 logs (measurements and contradictions)"
description: "The 18-row findings register on the owner's Findings sheet now carries dated evidence from the 07 Nov 2026 17:08–23:50 UTC access log and 5–7 Nov error log; records which rows are measured, which are \"not measured\" and why, and three log findings that contradict rows marked Done (PHP-answered 301s, acpt-files fallback marker, WS Form REST 401s)."
status: "active"
created_at: "2026-11-08T01:18:49.280Z"
updated_at: "2026-11-08T01:18:49.280Z"
content_hash: "30c8f4b91fdbed5109278f1e47435769cc6b1e1b7960f2f4046a9dbe4659aa39"
source_paths:
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "37ff6f9e-03bf-44ad-92de-73bc34968c9a"
memory_body_ids:
  []
---

# findings register — Evidence filled, and where the logs disagree with Status

Follows `eb5bd424-b713-49f9-8d25-19078e2ea885` (sheet updated: ID 1–18, Evidence, Last checked inserted)
and `c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (spec). Both still stand. This pass added no engine code; it
populated the **Evidence** column and the spec now records that sheet access works.

**Status: 13 rows measured, 4 rows explicitly "not measured", 1 row flagged as having no performance
evidence. Two rows marked Done are contradicted by the log. The owner has not yet ruled on statuses or
on adding a 19th row.**

## The measurement window

- Access log: **07 Nov 2026, 17:08–23:50 UTC, 2,999 requests** (the retained slice, via `logs_get`).
  Max total 1.42 s, PHP p99 1.04 s, **peak 2 concurrent PHP requests of 8 threads**. No 5xx.
- Error log: 5–7 Nov, same retrieval path. Contains `[cache-flush]`, `[slow-req]`, `[acpt-files]`
  markers and slow-query lines.
- The 40–180 s stalls (3–5 Nov) **predate the retained access log**, so the register says so rather than
  implying they were tested and absent.

## What the evidence column now says, by row

- **Row 1 (cold edge cache):** not measured — a header check from the workstation returns **403** (Kinsta
  bot challenge), and the cache-perf log shows HIT only, which says nothing about a location's first
  request.
- **Row 2 (long stalls):** no request over 10 s in the window; max 1.42 s; stalls predate retention.
- **Row 3 (full cache flushes):** error-log timestamps 01:34:38 (`action=deactivate`, WS Form activator
  → `wp_cache_flush`), 16:29:16 and 22:49:12 (`action=kinsta_clear_all_cache`, user 1).
- **Row 4 (bot bursts):** 137 requests from Google Cloud 34.x/35.x, no 5xx; "28 thread-limit events"
  remains the owner's undated record, not a measured figure.
- **Row 5 (thread limit):** peak 2 of 8 concurrent, p99 1.04 s in the window.
- **Rows 7, 15, 16 (slow editor, Polylang, EWWW):** not measured in this window — no evidence, stated
  as such.
- **Row 18 (WS Form IP):** no performance evidence; the window does show 63 `/ws-form/v1/` REST calls,
  31 of them 401.

Rationale kept in the sheet: every cell names its source and window, so a blank means unmeasured rather
than clean.

## Where the log contradicts a "Done" status (owner decision, not applied)

- **Row 8 — 301 redirects answered by WordPress, marked Done:** 195 × 301 in the window, **34 answered
  by PHP** at 0.18–0.29 s, including `/`, `/ar/`, `/robots.txt`, `/home/`, `/homepage/` and twelve
  legacy `/xx/service/` paths. The nginx rule is evidently not complete.
- **Row 11 — ACPT cache fall-back, marked Done:** `[acpt-files]` fires **260 times** on visitor requests
  5–7 Nov, each reporting `driver=redis, redis_test=OK now` — the marker keeps detecting a fallback.
- **Not yet a row:** WS Form REST fallback — 63 calls, 31 × 401 on form config, referred from real
  service pages. Offered as row 19; not created.

The statuses were deliberately left untouched: Status is owner-owned (see the two-store split in
`c1a31abb`), so changing them would be authoring his record.

## Mechanical detail worth keeping

- The register is written **by header name, never by position**, and unknown columns are left alone —
  that is what lets the owner add **Owner** (added this pass, human-owned, never written by a run) or
  reorder columns without breaking a run. Renaming an existing header, however, makes it an unknown
  column and stops that field being written.
- The title row is merged `A1:J1` / `A1:M1`; inserting a column mid-table leaves the merge short and
  needs re-merging.
- Inserting columns + copying header format + writing 22 cells worked; the **service account has
  view-only access to one sheet** and got HTTP 403 `PERMISSION_DENIED` on write there, while reads
  succeeded — access is per-sheet, not per-service-account.
- Text moved from Impact to Evidence only where the leftover sentence still read as an impact (row 4);
  in rows 5, 10, 13, 15, 16 the measurement *is* the impact, so moving it would blank the consequence
  cell — flagged for the owner instead of rewritten.

Source: `specs/kinsta-performance-merge.md` (layout and access now recorded, ~line 246), owner's
Findings sheet, `kinsta.logs_get` output for 07 Nov 2026.
