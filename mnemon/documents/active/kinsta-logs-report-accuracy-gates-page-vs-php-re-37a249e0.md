---
id: "37a249e0-6522-4288-add7-38d6dd739aea"
title: "kinsta-logs — report-accuracy gates: page vs PHP requests, finding_id-must-match-cited-signal, no \"99% of pages\""
description: "The report-accuracy change for the kinsta-logs performance report: page requests and PHP requests measured apart, the validator ban on ambiguous \"99% of pages\" prose, and the finding_id-cites-signal rule; plus the two open owner decisions it left."
status: "active"
created_at: "2026-11-16T09:14:51.049Z"
updated_at: "2026-11-16T09:14:51.049Z"
content_hash: "22ed4f06f761419b733fcde3c87852f4fb7cb07dd2e233fd03c68211d900b4e8"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_interpret.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_report_v2.py"
  - "specs/kinsta-report-accuracy.md"
session_ids:
  - "ef6841f9-3ccf-46c7-8a37-97bb407a08fc"
memory_body_ids:
  []
---

# kinsta-logs — report-accuracy gates

Status: **implemented, gate green 2026-11-16.** Spec of record saved in-repo at
`specs/kinsta-report-accuracy.md`. 13 files, ~259 insertions. This directly answers the validator
blindness found earlier: `fe6affe4-d78b-4483-86e0-555e9e981f8d` ("the validator cross-checks
nothing"). Related layout docs: `c6c9551c-2bdf-4f2c-addd-5ea581b840a2`, `de581059-7f7f-480e-8749-59b0edece312`.

## The rules that now hold

- **Page requests and PHP requests are measured apart.** The report no longer lets "99% of pages"
  blur the two: `perf_metrics.py` counts `page_requests` from `page_totals`, and
  `perf_interpret.py` carries it through. The old single number was ambiguous because page requests
  and PHP requests (beacons excluded) are different populations.
- **`_pages_99_errors`** (perf_interpret.py): any interpretation text matching "99% of pages" is
  refused — it must say "99% of page requests" or "99% of PHP requests". Scans headline, summary,
  actions, and card conclusions/observations (and after the review nit, card `next`/`unknown`/`done_when`).
- **`_finding_id_errors`** (perf_interpret.py): an action that cites a signal mapped (via
  `config/findings-map.json`) to finding N must carry `finding_id: N`, otherwise the report would
  badge a recurring finding as "new". The review's should-fix tightened it to refuse an action whose
  cited signals map to two *different* findings.
- **`page_p99_s` is persisted in `run_summary`** so the page tile's "vs last run" trend has a value to
  compare against (the second review should-fix).

## Where the code lives

- `perf_interpret.py` — `validate_v2` and the two gate helpers; `page_p99`/`page_requests` wiring.
- `perf_metrics.py` — `page_requests = len(page_totals)`.
- `perf_analyze.py`, `perf_exec.py`, `focus.py`, `fetch_logs.sh`, `build_performance_report.py` —
  supporting changes.
- `config/findings-map.json` — signal→finding mapping the citation gate reads.
- Tests: `tests/test_report_v2.py` (`test_finding_id_must_match_cited_signal`,
  `test_refuses_99_percent_of_pages`, `test_page_speed_tile_and_php_work_table`),
  `tests/test_perf_metrics.py`.

## Open owner decisions (left as follow-ups, not blockers)

1. **Page tile borrows criterion C2's 2 s target**, which is defined for all-PHP p99. A dedicated
   page threshold needs a one-line decision from the owner.
2. **Finding #21 shows "seen" whenever any BYPASS exists** (no threshold). Honest for a monitor
   finding, but the owner may want a threshold.

## Verification at ship time

`bash check.sh` → ALL GREEN; `validate_performance.py` → VALIDATE: ALL PASSED; independent review
(no blocker, 2 should-fix + 1 nit, all fixed). The live run wrote only a `--draft` report; the real
findings register was untouched (latest run still 2026-11-14 11:16 UTC).
