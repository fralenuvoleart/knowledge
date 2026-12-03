---
id: "c6c9551c-2bdf-4f2c-addd-5ea581b840a2"
title: "kinsta-logs performance report — pies at Key numbers, paired Timeline lines (Nov 2026)"
description: "Owner-specified chart layout for the kinsta-logs executive report: the two pies at the end of Key numbers, the Timeline's line charts merged into two rows (visitor-vs-bot beside PHP-per-15-min; status-codes beside cache served/not-served %), and the standalone \"Pages not served from cache\" chart removed."
status: "active"
created_at: "2026-11-13T14:29:42.091Z"
updated_at: "2026-11-13T14:29:42.091Z"
content_hash: "ec18b237e1a14dc896e60bf8b8cca21fe08010ae48076c8f991e4e93a9b8e903"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/access_appendix.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
session_ids:
  - "3ce4b9d9-e953-49fb-a0c0-003f15fafe5c"
memory_body_ids:
  []
---

# kinsta-logs performance report — pies at Key numbers, paired Timeline lines

Status: **implemented and shipped, 2026-11-13, commit `0bcf7ab` "kinsta-logs: pies at Key
numbers, merged line pairs in the Timeline".** Report shape and section inventory:
`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`. The peak-block placement rule that also shapes the body:
`de581059-7f7f-480e-8749-59b0edece312`. Earlier five-change implementation record:
`2ad6962c-6101-47a9-8319-4624f70bc27c`.

## The layout that now holds

- **End of Key numbers:** two pies side by side — **Status codes** and **Cache results in the
  window** — with legends on the right.
- **Timeline row 1:** **Requests per hour — visitor vs bot** beside **Requests handled by PHP
  (per 15 min)**. PHP deliberately keeps its own 15-minute granularity; it is not resampled to hourly.
- **Timeline row 2:** **Status codes per hour** beside **Cache results per hour**, now shown as
  **served % vs not-served %** so the miss rate is the visible "not served" line.
- The standalone **Pages not served from cache (%)** chart is gone; its miss-rate meaning moved
  into the served/not-served pair.

## Rationale worth keeping

- A one-number miss rate does not need its own chart when the same information is a second line in
  the cache-results chart: "served" and "not served" sum to 100 %, so the gap is the miss rate.
- PHP is sampled at 15-minute resolution and is left at that resolution — upsampling it to hourly
  would distort the burst shape, and the visitor/bot chart is already hourly.
- No theme change was needed for the pie legends: the shared theme's native `pies` layout already
  right-aligns legends whenever the pies are wide enough.

## Where the code lives

- `build_performance_report.py` — `body_charts` is now the join of
  `access_appendix.status_chart`, `access_appendix.bot_hour_chart`, `access_appendix.cache_chart`;
  the pies are emitted after the tiles (end of Key numbers).
- `access_appendix.py` — chart functions replaced to emit the row/pie specs.
- `perf_report.py` — `cache_miss_chart` removed (its data now feeds the served/not-served line);
  the `php_line` helper supplies the 15-minute PHP series.
- `perf_exec.py` — `chart_row` removed; `render`/`build` now carry `body_charts` through.
- Tests: removed `test_a3` (cache_miss_chart), removed `test_zero_only_slow_chart_is_dropped`
  (chart_row), updated `test_access_appendix`, dropped the cache_miss test in `test_actionable`.

Checks at ship time: `seo/check.sh` → ALL GREEN, `validate_performance` → VALIDATE: ALL PASSED,
PDF re-exported.
