---
id: "81010414-9d22-47a3-aa5c-947fbe6c2a62"
title: "kinsta-logs performance report — peak tables cap by URL, sides are per client session (third review round, Nov 2026)"
description: "Why the peak table cap counts URLs rather than rows, how admin/front-end is decided per client session, the split-URL request that was being hidden, the cosmetic leftovers, and the open recurrence false-positive from the owner's own test traffic."
status: "active"
created_at: "2026-11-12T03:00:48.317Z"
updated_at: "2026-11-12T03:00:48.317Z"
content_hash: "913e2fe4143c84dc49e9db57663ecd970abe7faa6acfe06eb4ce438366fd534f"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_activity_views.py"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - "specs/kinsta-performance-report-v2.md"
session_ids:
  - "5f7c8a79-bc82-4e99-b2bd-9123452fdeb0"
memory_body_ids:
  []
---

# kinsta-logs performance report — peak tables cap by URL, sides are per client session

Third review round on the 11 Nov 2026 live report. It extends, and does not replace, the implementation
record `2ad6962c-6101-47a9-8319-4624f70bc27c` (the five Nov 2026 changes) and the length rule
`64689e63-1e4a-4057-961f-5b1282b2fe6c`. Status: **implemented and proven, 2026-11-12**; one recurrence
defect is open and unapproved (below).

## The bug: the cap counted rows, the remainder counted URLs

The peak table is capped so it cannot grow without bound. The cap was applied to **rows**, while the
"… N other URLs" remainder was computed from **URLs**. When one URL is requested by both an admin session
and a front-end visitor it contributes two rows but one URL, so the two counts disagreed and the leftover
row was suppressed — requests disappeared from the table with no remainder to account for them.

The reviewer's reproduction: 45 requests across six rows all belonging to five URLs. Six rows exceeded a
five-row cap, so one row was dropped, while "other URLs" was 5 − 5 = 0 and printed nothing.

## The rules now in force

- The cap is **by URL, not by row**: the five busiest URLs by total requests, each keeping every side it
  has — up to 10 rows. A URL reached by two different sessions appears twice, once per side, because its
  requests are not interchangeable.
- The remainder is URLs minus URLs and carries its own request count: `… 7 other URLs | 7`. Shown plus
  remainder must equal every request in the peak (e.g. 5+2+1+1+1 shown, `… 7 other URLs | 7`, 17 of 17).
- Side is decided **per client session over the window**, not per row: an address is admin for the whole
  session if any of its requests in the window is an admin URL. An editor's `admin-ajax.php` and
  `/wp-json/` reads therefore count as admin even when the specific peak row is a plain page view, and a
  front-end hit from that same session is labelled admin too. Counts come from the peak rows only.
- Why per session: the alternative — labelling each row by its own URL — produced the "editor's REST
  reads are admin" guarantee only by luck; the first implementation passed the test for the wrong reason,
  and the guard test could never fail. The session rule is what the test now pins.

## Evidence of the fix

- `test_activity_views.py` → **19 passed, 0 failed**, including the split-URL reproduction
  (`test_c2_a_split_url_cannot_hide_requests`) and a residual-label test.
- `bash seo/check.sh` → **ALL GREEN**; rebuilt report prints `VALIDATE: ALL PASSED`, **16 pages**.
- `grep -c "in flight"` on the report → **0**; `grep -c "Open high-priority tasks"` → **1**.

While fixing this, `_counter_of` was missing from the module (a `NameError` surfaced only when the test
ran) and the peak-fragment test asserted on helpers extracted into a scratch script rather than the module
— a reminder that reproducing the reviewer's case through the real entry point is the only proof that
counts.

## Known cosmetic leftovers (not code faults)

- The failed-command marker on a collapsed WP-CLI row is matched from the text rather than read from a
  stored flag; the failure count is correct.
- Single-item clusters read "1 WP-CLI command", which is slightly odd phrasing.
- One template line still reads backwards: "Did we have 404 bursts from a single client? **No.** 20 % of
  them…"

## Open, unapproved: recurrence is decided from raw log matches

The findings register marked "WS Form config 401" as recurring ("showed up again"). Checked against the
raw log, the only match was `11/Nov/2026:08:37:23 +0000 GET /wp-json/ws-form/v1/config?t=… 200` from
`180.194.202.116` — the owner's own admin address — with referer
`?gclid=claudetest1111` and a `Claude/…` user-agent. So it was a self-test page load, not visitor traffic,
and it was a 200, not the 401 the finding describes.

Cause: recurrence is decided from raw log matches with no exclusion for the site's admin addresses
(already listed in `site-context.md`) or for test parameters such as `claudetest`. The same gap would let
the owner's own plugin work and test clicks mark any finding as recurring. Proposed and awaiting the
owner's approval: exclude admin IPs and `claudetest`-style parameters, with a test that feeds in exactly
the line above and expects no recurrence.
