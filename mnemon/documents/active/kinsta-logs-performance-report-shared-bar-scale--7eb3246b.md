---
id: "7eb3246b-2a06-4807-a432-dec1c5216936"
title: "kinsta-logs performance report — shared bar scale, JS-error table columns, appendix order, summary wording (Nov 2026)"
description: ""
status: "active"
created_at: "2026-11-17T20:39:30.627Z"
updated_at: "2026-11-17T20:39:30.627Z"
content_hash: "8b3e896bb478aa3a87416722973db8c74a8c662ac479201dae86ffd7611b5d55"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - ".agents/skills/kinsta-logs/scripts/rum.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_rum.py"
  - ".agents/skills/report-export/scripts/themes/report.typ"
session_ids:
  - "423f54ce-88e8-4138-be71-f2c89567ec32"
memory_body_ids:
  []
---

# kinsta-logs performance report — shared bar scale, JS-error table columns, appendix order, summary wording

Status: **implemented and shipped, 2026-11-17/18; gate ALL GREEN.** Report under revision:
`~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611170937_performance.md`
(matching PDF). Skill repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`.

Four layout/wording refinements from the owner's review of the 17 Nov 2026 report. Each is a
persistent convention now, not a one-off edit.

## 1. One shared bar scale for every "Left before page load completed" chart

All split-bar charts share a single `maxValue` so bars are comparable across charts, not only within
one. The non-obvious part — and the source of a correction round — is **which groups set that max**:

- **Correct:** the max is the highest "Left" % among the groups *actually rendered*. For countries the
  chart is capped at the top 8 by views, so the max comes from those 8.
- **Wrong (first attempt):** taking the max over *all* raw groups. A tiny-sample group — HK, 1 of 4
  views, 25.0% — stole the scale, so RU's 14.5% shrank from full width to ~58%.

Owner's framing: RU 14.5% was full width in the previous report and should stay the reference.
Rule: **compute `maxValue` from the displayed groups only; tiny-sample outliers outside the rendered
set must not widen the scale.**

## 2. JS errors table columns

The "Top JavaScript errors" table now carries "Top page" and "Top Browser" (owner corrected "Top UA"
→ "Top Browser"). The Top page cell drops or truncates the query string, because a full URL overflows
the cell.

## 3. Appendix order

"Change since previous run" is the very first section of the Appendix (the owner first said "move to
the end", then corrected it to the top). Extends the appendix-order rule in
`de581059-7f7f-480e-8749-59b0edece312`.

## 4. Summary wording and section title

- Summary prose: "Visitors" (not "Real visitors"), "Ad-click views" (not "Ad-click page views"),
  "organic views" (not "organic page views").
- Section title: "What changed since last run" (was "What changed").
- Fits the plain-prose rule in `00b6f843-a90d-4b6e-b1fe-dfa138f40e18`.

## Where each change lives

- `perf_exec.py` — `_split_block` emits `chartTitle` "Left before page load completed" and the shared
  `maxValue` (computed from displayed groups); JS-error table head adds Top page / Top Browser with
  query-string truncation; summary wording; section title "What changed since last run".
- `build_performance_report.py` — appendix `sections` dict places "Change since previous run" first.
- `validate_performance.py` — section-order/validation list updated ("What changed since last run").
- `scripts/themes/report.typ` (report-export skill) — typst theme updated for the new columns/scale.
- `rum.py` + `scripts/tests/test_rum.py` — Top page query-string handling.
