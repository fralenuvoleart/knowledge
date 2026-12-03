---
id: "0500230f-0ea5-4ad4-846e-1538c41a6eb0"
title: "kinsta-logs performance report — page-6 conversion tables: 2/3 table + 1/3 bars, one chart-label standard (Nov 2026)"
description: "Owner-defined rule set for the page-6 load-time/form and abandon tables: tablechart block renders the report's own data-table at 2fr with the chart at 1fr, chart titles must be the shared chart-title style, and label sizes come from theme constants rather than per-chart invention."
status: "active"
created_at: "2026-11-21T15:49:40.417Z"
updated_at: "2026-11-21T15:49:40.417Z"
content_hash: "86951432260c5ec631e3b683e2c92392f4f9429c1024da60735e6aca9b116d80"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_rum_section.py"
  - ".agents/skills/kinsta-logs/scripts/md_to_typst.py"
  - ".agents/skills/kinsta-logs/references/theme-report.typ"
  - ".agents/skills/kinsta-logs/scripts/tests/test_md_to_typst.py"
session_ids:
  - "b491a3ff-6e51-47e9-a6d8-3a809f8527dd"
memory_body_ids:
  []
---

# Page-6 conversion tables: one table style, one chart-label standard

Status: **implemented and shipped**, build `ac27a7fc` of the `pbservices.ge` performance report
(`~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_20261120_performance.pdf`,
page 6). `validate_performance` → VALIDATE: ALL PASSED; gate ALL GREEN. Report shape and section
inventory: `ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`. Chart pairing conventions elsewhere in the report:
`c6c9551c-2bdf-4f2c-addd-5ea581b840a2`; PDF theme fixes: `ba457a3a-64ba-42ef-8f31-5fe8a41d3681`.

## The rule set (owner words, distilled)

Two blocks on page 6 — *Load time → page views → form starts → forms sent* and *page views → left
before load* — are each **a report table at 2/3 beside a chart at 1/3**, in one row:

| Requirement | Detail |
|---|---|
| Table | rendered by the report's own `data-table` (header fill, borders, zebra, padding) — never a bespoke Typst table |
| Widths | `#grid(columns: (2fr, 1fr), column-gutter: 8mm, align: top)` |
| Chart | vertical bars (`vbars`, 150 pt × 92 pt), top-aligned with the table header so it does not rise above it |
| Chart title | the shared `chart-title` — the exact font, size and weight of "Abandon before load — Views with site JS errors". Not a sentence, not `% of page views…` prose |
| Labels | one universal standard for every chart: 9.5 pt labels, 9 pt values, 8.5 pt axis — the sizes the split chart already used; defined once in the theme |
| Colour | form starts `generic`, abandon `abandon` (house yellow `#f59e0b`) |
| Rate column | header `Rate`, value `0.0%` — no 95 % range in the table |

Two corrections produced this: the chart was drawn horizontally when vertical was asked for, and label
sizes were invented per chart instead of copied from the split chart. The owner's objection is the
reusable rule: **the universal font/size/style must be reused from the existing component, not
re-derived** — one chart-label standard, defined once, applied to every chart.

## Where the code lives

- `.agents/skills/kinsta-logs/scripts/perf_rum_section.py` — `correlations_section` emits the
  `tablechart` specs (load-time block ~line 483, abandon block ~line 520), each with
  `head`/`rows` and a `chart` of `type: "vbars"`.
- `.agents/skills/kinsta-logs/scripts/md_to_typst.py` — `_tablechart()` renders a `tablechart` block to
  the 2fr/1fr grid: `chart-title([title])` as the lead, then `data-table(...)` and `report-chart(...)`.
  `symbols` in the import header must list `chart-title`, otherwise the render fails on an undefined name.
- `.agents/skills/kinsta-logs/references/theme-report.typ` — `chart-title` (15 px semibold) and
  `vbars-chart` (150 pt × 92 pt, 20 pt axis gutter, 68 pt bottom) are the single source; all chart label
  text goes through theme size constants rather than literals.

## Gotchas worth keeping

- A `tablechart` block is JSON. A Python literal `true` written into the spec dict raises
  `NameError: name 'true' is not defined` inside the report builder and stops the rebuild — JSON `true`
  must go through the JSON→Typst converter, which emits Typst `true`.
- `_tablechart` falls back to a code block (with a warning) when the JSON is invalid or `head` is empty —
  so a silently unstyled page usually means a malformed spec, not a theme problem.
- A table title and a chart title are different slots: `title` heads the grid, `chartTitle` heads the
  chart. Putting the prose title in `chartTitle` is what produced the rejected `% of page views…` heading.
