---
id: "f81e0d68-c901-493d-8d60-0e81c8194dad"
title: "kinsta-logs — four pipeline defects found on the 2026-11-10 live run, open pending owner approval"
description: "Defect list found while building report_pbservices.ge_live_202611102317: cache-log line mismatch between two parsers, wrong \"largest refusal\" lead in the security appendix, pluralisation, and a fresh-run crash in build_performance_report when .run_state.json has no context_path. Each with file:line, cause and one-line fix; no code changed yet."
status: "active"
created_at: "2026-11-10T23:24:13.963Z"
updated_at: "2026-11-10T23:24:13.963Z"
content_hash: "4ebf1496c162293593a53d4c1bf674d3728e88e3ed6873673ba9317f194c3db5"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/access_appendix.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_correlate.py"
  - ".agents/skills/kinsta-logs/scripts/log_classify.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - "Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611102317_performance.md"
  - "Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611102317_performance.pdf"
session_ids:
  - "014c9d4d-ab10-4157-9918-9ed2d29bb701"
memory_body_ids:
  []
---

# kinsta-logs — four open pipeline defects (2026-11-11)

Found while building the live performance report for `pbservices.ge`, window 10 Nov 2026 11:52 →
23:16 UTC (8,000 requests, 11.4 h). Output of that run:

- `Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611102317_performance.md`
- `Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611102317_performance.pdf` (13 pages)

The report passed `VALIDATE: ALL PASSED` and was exported; these defects are about content correctness
and robustness, not the build. **Status: found, root-caused, none fixed — the owner was asked whether to
spec the fixes; no answer recorded in that session.** Repo `~/code/automations`, skill
`.agents/skills/kinsta-logs/`. Related: `a5228d83` (migration implemented), `1aabfb9d` (appendix shape).

## 1. Two cache-log parsers disagree on the population → the report contradicts itself

The body's origin-cache table and the appendix cache pie are computed from different line sets:

| Where | Requests | BYPASS |
|---|---|---|
| Body, "Origin cache" section | 990 | 49 |
| Appendix, cache pie | 946 | 5 |

Cause: `perf_correlate.parse_cache_log` keeps the 44 `::1` WP-Cron lines that
`log_classify.analyze_cache_log` deliberately excludes. Fix is one line — exclude `::1` in the
correlate parser too, so both read the same population.

This matters because the body figure is the one quoted in prose ("564 of 990 origin-reaching requests
were HIT, 57 %"), and a reader comparing pages sees two totals.

## 2. Security appendix names the wrong "largest refusal"

Printed lead: *"500 is the largest refusal: 1 requests from 1 clients, the busiest being `189.12.12.81`
with 1."* while 403 has 78 requests from 23 clients.

Cause: `scripts/access_appendix.py:320-335` builds rows in a fixed code order
(`500, 502, 503, 504, 403, 401`) and then treats `rows[0]` as the maximum. Fix: select the lead row by
request count, keep the display order as it is.

## 3. Singular counts print as plurals

"1 requests", "1 server errors" in prose (`scripts/perf_exec.py:405` and the same pattern elsewhere).
Cosmetic but visible on the exported page. Fix: a small plural helper used at the print sites.

## 4. Fresh-run crash in the draft report build

`build_performance_report.py:287` raises `TypeError: stat: … not NoneType` on a fresh run because the
code only falls back to a default when `.run_state.json` is missing — but on a new run the file exists
with **no `context_path` key yet**. Harmless on this run (the build was re-run after the access analysis
had written the context) but it loses the draft on every fresh run. Fix: fall back when the key is
absent or null, not only when the file is missing.

## Verification used in that run

`perf_interpretation.json` written and re-read; `validate_performance.py` → `VALIDATE: ALL PASSED`
twice; PDF metadata checked (Typst 0.15.1, 13 pages, not encrypted). Figures quoted in this document
(cache 990/49 vs 946/5, 403 = 78 req / 23 clients) come from the exported PDF's own text.
