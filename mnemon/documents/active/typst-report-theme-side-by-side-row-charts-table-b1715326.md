---
id: "b1715326-6497-455f-8062-69a653f50a06"
title: "Typst report theme: side-by-side row charts, table formatting, and one chart-label standard (Nov 2026)"
description: "How the Typst report theme reuses row-chart for side-by-side table+chart rows, why definition order and the data-table path break the theme, pt-not-px, and the single shared chart-label standard (Nov 2026, pbservices.ge page 6)."
status: "active"
created_at: "2026-11-21T15:37:01.506Z"
updated_at: "2026-11-21T15:37:01.506Z"
content_hash: "ccb82663856f7433edbb3544bbf72ad350dfce98564754d7c479ac19c308bd21"
source_paths:
  - ".agents/skills/report-export/references/theme-report.typ"
  - ".agents/skills/report-export/tests/test_theme_render.py"
  - ".agents/skills/kinsta-logs/scripts/md_to_typst.py"
session_ids:
  - "7c08548f-2850-4040-9a79-b40e3ce75fae"
memory_body_ids:
  []
---

# Typst report theme: row charts, table-in-chart, one label standard

Status: implemented and shipped, 2026-11-21, `pbservices.ge` performance report page 6 (build `1a6ebc97`,
`VALIDATE: ALL PASSED`). Theme: `.agents/skills/report-export/references/theme-report.typ`; markdown
conversion: `.agents/skills/kinsta-logs/scripts/md_to_typst.py`; failing test that found the first bug:
`.agents/skills/report-export/tests/test_theme_render.py` (`test_every_chart_shape_compiles`, one case per
shape such as `chart='row table vbars'`).

## Owner corrections that drove the work

- "There is already a template for side by side layouts, use it" — do not hand-build a grid in the report
  body; compose the existing template.
- "The table lost its formatting" — a table placed inside a chart row must still be the theme's table.
- "The charts are too high" and "don't you have a universal formatting?" — chart height must line up with
  the neighbouring table, and labels/legends must come from one shared definition, not per-chart numbers.

## The template to reuse

`row-chart(spec)` in the theme lays out 1..n chart items in a grid:

- `items` — each item carries `type`; supported nested kinds are `pie`, `pies`, `line`, `bars`, `table`,
  `vbars`.
- `columns` — defaults to the item count.
- `widths` — uneven split, e.g. `(2, 1)` = table 2/3, vertical chart 1/3; default equal tracks.
- `title` — optional, drawn with `chart-title`; block is `breakable: false`, gutter 8 mm / 6 mm.

`split-chart(spec)` is the separate two-pane variant; `report-chart(spec)` dispatches on the top-level
`type` to `pie`/`pies`/`line`/`bars`/`vbars`/`table`/`funnel`/`row`/`split`.

## Failure modes found, in order

1. **`error: unknown variable: table-chart`** (row of table + vbars). Typst resolves in document order, so
   `row-chart` may only call helpers defined above it. `table-chart` sat at line ~514 while `row-chart` was
   at ~383. Fix: order the definitions `pie, line, vbars, table, bars, funnel, row-chart, split-chart,
   report-chart` — helpers first, dispatcher last. Any new chart kind must go above its first caller.
2. **Table lost its formatting.** `md_to_typst.py` must convert each pipe table to
   `#data-table(columns: <column_specs>, zebra: …, dense: …, head: (…), rows: (…))`, never to plain text or
   to a raw pipe table: `data-table` owns header fill, borders, zebra rows, padding, and the inline-code chip
   rule. Rows with a wrong cell count are padded/trimmed with a `NOTE line N` on stderr, because Typst
   renders the misalignment silently. `dense` is set for ≥6 columns, or ≥5 columns with a cell ≥24 chars.
   `column_specs()` gives short tag/pill columns a fixed `pt` width so a non-wrapping pill cannot spill.
3. **`error: unknown variable: px`.** Typst has no `px` unit. Markdown/CSS-derived sizes (`15 * px`) must be
   emitted as points (`15pt`) — this crashed the whole Typst export and silently degraded to the WeasyPrint
   fallback (charts as tables, dashboard blocks as plain text), so a "successful" PDF write is not proof the
   theme ran; check the engine line, not just the file.
4. **Charts too tall / labels inconsistent.** Fix: chart height clipped to 92 pt and top-aligned with the
   table header, and one shared label standard defined once in the theme — 7 pt for labels and values,
   6.5 pt for axis ticks — instead of per-chart sizes.
5. **Colour convention** for this pair: form starts use the house blue (generic), "left before load" uses the
   house yellow `f59e0b` (`abandon`), not a one-off colour.

## Verification habit

Compile the whole shape matrix (`python3 -m unittest tests.test_theme_render`), build the real PDF and require
`VALIDATE: ALL PASSED` plus a new build hash, then look at the rendered page (PNG crop of the page) before
claiming the layout is fixed. The export's degraded fallback means tests and validation must go green *and*
the report must have been rendered by the Typst engine.
