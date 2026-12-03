---
id: "fe6affe4-d78b-4483-86e0-555e9e981f8d"
title: "kinsta-logs — two silent correctness bugs in the 2026-11-13 live performance report, plus validator blindness"
description: "Defect investigation on report_pbservices.ge_live_202611130014: wrong request-index base in signals.py/perf_analyze.py makes the PHP-time attribution table disagree with the cards by 13×, a missing `metric` key in perf_metrics.py makes focus.py mark a passing finding as seen, the validator cross-checks nothing, and pluralisation still leaks. Each with file:line, verified numbers and the test that would prove the fix; no code changed, awaiting owner approval."
status: "active"
created_at: "2026-11-13T00:24:37.684Z"
updated_at: "2026-11-13T00:24:37.684Z"
content_hash: "7cdb67784223995d126c842d27e3f5f77d71ff1046f355c66c669c8681ce0d70"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/focus.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - "Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611130014_performance.md"
session_ids:
  - "80580a6f-964b-43b1-8599-cdad4ee59fa3"
memory_body_ids:
  []
---

# kinsta-logs — the report contradicted itself (2026-11-13 run)

Run: `~/code/automations`, skill `.agents/skills/kinsta-logs/`, site `pbservices.ge`, env `live`.
Window 12 Nov 2026 07:15 → 13 Nov 2026 00:12 UTC · 8,000 access lines / 16.95 h · 3,580 PHP
requests · peak 20 in flight vs 8 workers · 0 fivexx · 0 requests over 10 s.

Outputs:

- `Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611130014_performance.md`
- `Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611130014_performance.pdf` (15 pages)

`VALIDATE: ALL PASSED` and the PDF exported cleanly — that is exactly the problem below.

**Status: found, root-caused, nothing fixed. The owner was given the list and asked whether to plan
the fixes; no approval recorded in that session.** Build order used: run
`orchestrator.py --site pbservices.ge --env live` → `build_performance_report.py` →
`export_pdf.py`. Successor to `f81e0d68-c901-493d-8d60-0e81c8194dad` (four earlier defects on the
10 Nov run); its defect 3, pluralisation, is the same bug as item 4 here and is *not* new.

## 1. Attribution table and cards disagree by 13× — index base mismatch

The finding cards say the 58 credential-file probes cost **69.5 PHP seconds**; the appendix table
"Which requests used the most PHP time" says **5.1** for the same 58 rows. Likewise 50.3 in the cards
vs **9.3** for the dead-page 404s.

Cause, confirmed by recomputing both ways on this run's own data:

- `signals.py:103` drops admin-IP rows (`_is_evidence`, `ignore_ips`) before indexing, so the
  `row_idx` written at `signals.py:138` points into a **7,909-row** list (91 admin rows removed).
- `perf_analyze.py:256` and `:265` then apply those indices to the full **8,000-row** `access_rows`.

Recomputed on the filtered list: 69.5 s. On the full list: 5.1 s. So the cards are right, the appendix
table is wrong, and so is every "% of PHP time" figure printed beside an action.

Also worth keeping: this is why quoting "share of PHP time" from the appendix is unsafe until fixed —
the denominator (985.1 PHP-seconds) is unaffected, the numerators are not.

Bad sizes and proof: the same 58 rows, two totals. A regression test must assert the attribution
total equals the sum the code path that built the finding cards used.

## 2. A passing measurement is reported as a launched warning

Page 1, "Open high-priority tasks": *Slow uncached renders — 99 % under 1.5 s (target 2 s)* carried
a yellow dot, and the lead read "8 P0/P1 findings are open; **2** of them showed in this window".
Only one did.

Cause: `focus.py:88` matches a finding's `metric` against `criterion["metric"]`, but
`perf_metrics.py:469` never writes that key — the context criteria rows carry only
`id, text, measured, op, target, state, unit` (verified by dumping the keys). The lookup always
misses, falls through to "value > 0", and any non-zero metric counts as breached.

Findings marked seen this run: **6, 7, 9, 25** — 7 is the false one (PHP p99 1.54 s, target ≤ 2 s).
Acceptance test: the seen set must drop 7 and keep 6, 9, 25.

## 3. The validator cannot catch either bug

`VALIDATE: ALL PASSED` on a report whose cards and appendix differ by 13×. `seo/check.sh` and the
report validator check section order, component specs and wording; nothing cross-checks a table
against the signals or metrics that produced it. Any fix for items 1–2 therefore needs its own
assertion, not a rerun of the validator.

## 4. Pluralisation still leaks (already known — see `f81e0d68` defect 3)

- "using 1 addresses" — `perf_exec.py:583` and `:593`
- "1 distinct client IPs in the 20 sampled" — `perf_report.py:181`

Cosmetic, visible on the exported page, same root cause as the earlier "1 requests".

## Evidence worth reusing

- `refresh_evidence()` in `perf_metrics.py` is correct and should not change: a quiet source refreshes
  the evidence text but sets `seen=False`, so a closed finding does not appear to come back. The bug is
  only the criteria-key lookup in `focus.py`.
- `evaluate_criteria()` already refuses to pass an absent measurement (`NOT VERIFIABLE`), so the
  "missing metric = bad result" failure mode is closed on that side; item 2 is a *different* lookup.
- The finding→source mapping lives in a config file keyed by finding id
  (`metric:<key>` / `signal:<id>`), editable without code — the natural place to hang a cross-check
  for item 3.
- Prose that was generated twice (agent readability pass + rebuild) revalidated green both times; the
  prose pipeline itself is not implicated in any of the four.
