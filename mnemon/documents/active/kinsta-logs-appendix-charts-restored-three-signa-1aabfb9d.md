---
id: "1aabfb9d-8964-43c0-b2d9-26aae0a11ad3"
title: "kinsta-logs appendix — charts restored, three signal sections, legacy analyzer skeleton removed (Nov 2026)"
description: "Continues a5228d83: final appendix order, the four per-hour charts rebuilt from the run's existing data, the three cross-signal/security/burst sections as computed tables under their original titles, and the narrowing of context.json to data-only (report skeleton and --validate dropped from analyze_logs.py)."
status: "active"
created_at: "2026-11-10T05:44:44.758Z"
updated_at: "2026-11-10T05:44:44.758Z"
content_hash: "6d28da441be8c50f704bdb8fa40c77a626c733564b85fc7cae6b7a276bf20fde"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/access_appendix.py"
  - ".agents/skills/kinsta-logs/scripts/analyze_logs.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_access_appendix.py"
  - "Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611100200_performance.pdf"
session_ids:
  - "af23cefd-ec30-42f0-ae02-ddbdc8d03070"
memory_body_ids:
  []
---

# kinsta-logs appendix — charts, signal sections, legacy skeleton removal

Follows `a5228d83-8cd9-4ff3-980b-c1e3c21871b6` (one-report migration landed) and the owner decision in
`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`. Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`.
Run under test: `~/Documents/Reports/pbservices.ge/kinsta-logs/runs/live-2026-11-10_015208/`
(8,000 requests, ~40 h window).

**Status: landed and verified** — validator passes, PDF re-exported at 14 pages, `TESTS_OK`.

## 1. Legacy report generator removed from `analyze_logs.py`

`analyze_logs.py` went **1,069 → 255 lines**. Removed: the report-skeleton builder, its `--validate` mode,
the marker/forbidden-section constants, and the `llm_instructions` block that only the retired analyst read.

`context.json` now carries only what the surviving report reads:

`site_name, env_name, hours, error_clusters, error_meta, access_data, cache_data, cross_results,
scanner_paths, data_errors`

**Contract change worth knowing:** a run folder's context file no longer contains a report skeleton. Any
older tooling that expected one would notice; nothing in the repo reads it any more. Re-ran the analyzer
end to end after the cut — still 8,000 requests, appendix unchanged.

## 2. Four per-hour charts restored (old report parity)

No re-fetch was needed: the run already computed `access["hourly_status"]` (hour buckets per status
class) and the cache layer's `hourly` per cache result. Charts are emitted as fenced ```chart blocks
carrying JSON specs (single series: `labels`/`values`/`color`; two panels: `{"type":"row","widths":[1,1],
"items":[...]}`), which the Typst template turns into series via `_series-of`.

- **Status codes and errors** — responses per hour (2xx/3xx/4xx, 5xx only when present) beside the
  status-family pie.
- **Origin cache** — cache results per hour (HIT/MISS/BYPASS/EXPIRED) beside the cache pie, with the
  window stated in the title.

Both sit next to the pie that summarised the same data, so the reader gets shape and total together.
Compact charts label only the peak point; that is the template's existing behaviour, not a new loss.

## 3. Three cross-signal sections — tables, not prose

The management report's three commentary sections returned to the appendix as **computed tables**, placed
right after Traffic notes:

| Section (title kept) | Table it now shows |
|---|---|
| Convergent Cross-Signals | URLs appearing in ≥2 of the cache-miss, error and burst lists, with per-list counts; when nothing overlaps it prints the old sentence that the findings are independent |
| Attack/Security Findings | each 401/403/5xx with request count, distinct clients and the busiest client |
| Concentrated Traffic Spikes & Bursts | any source sending ≥40 % of its requests to one URL, with the server itself and `robots.txt` filtered out |

**Owner correction on naming:** the first cut renamed these to "Traffic signals" with subheadings
(One URL, several lists / Refused and failed requests / One source, one URL). The owner asked why the
titles changed — the instruction had been to *move* the sections, not rename them. Titles were restored
and the section order matches the old report. Lesson: content may be modernised (prose → computed table),
titles are the owner's.

Mapping kept for reference: Convergent Cross-Signals → overlap table · Attack/Security Findings →
refused/failed codes · Concentrated Spikes & Bursts → single-source concentration.

## 4. Final appendix order (this run)

Traffic notes · **Convergent Cross-Signals** · **Attack/Security Findings** · **Concentrated Traffic
Spikes & Bursts** · Status codes and errors · Top visitor IPs · Live probe · **Bot traffic** · Signals ·
Not verified.

Bot traffic was moved to sit directly above Signals (owner request), verified in the exported PDF
(pages 9–10 hold Traffic notes through the burst table).

## 5. Verification

- `validate_performance.py` → `VALIDATE: ALL PASSED`; PDF export → 14 pages.
- `tests/test_access_appendix.py` extended with `test_status_and_cache_charts_carry_both_halves` and
  `test_traffic_signals_names_the_overlap_and_the_refusals`; existing
  `test_a_missing_source_is_omitted_not_faked` caught the 403-only edge case and was fixed.
- Suite green at the end (`TESTS_OK`), pages spot-checked as images.

## Known leftover

The analyst's written security verdict ("no security incident, nothing served") was not carried over —
the tables show the same facts without a sentence drawing the conclusion. If it is wanted back, it fits
as one sentence in the summary, not as its own section.
