---
id: "ba457a3a-64ba-42ef-8f31-5fe8a41d3681"
title: "kinsta-logs PDF theme: dashboard inline-code chips were invisible, and 50 %/95 % under labels"
description: "Why URLs were not highlighted in the dashboard-layout PDF report (near-white inline code on white paper, and card log tables that bypassed the raw show rule), the two theme fixes, the pixel-count way of proving a chip rendered, and the owner's final latency-label wording that supersedes the \"Half under\" wording in 0ec9976c."
status: "active"
created_at: "2026-11-10T03:49:08.137Z"
updated_at: "2026-11-10T03:49:08.137Z"
content_hash: "ec0e86827471bfdc8b20bd84b04a66bc73efc105e90e469c6b7090c6a9ae4aec"
source_paths:
  - ".agents/skills/kinsta-logs/references/theme-report.typ"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
session_ids:
  - "d05bedee-9251-47e0-8392-526db3eaddf0"
memory_body_ids:
  []
---

# kinsta-logs PDF theme: invisible URL chips, and the latency-label wording

Follow-up to `0ec9976c-d2a6-495b-a0a5-5c3c94bfc370` (10 Nov run + first pass at removing
p50/p95/p99 from the printed report). That record's label table is now **superseded on one row**: the
owner rejected `Half under` (see below). Its findings about the srcset burst are unaffected.

Files touched: `.agents/skills/kinsta-logs/references/theme-report.typ` (shared Typst theme) and
`.agents/skills/kinsta-logs/scripts/perf_report.py`.

## Latency labels: "50 % under" and "95 % under", never "Half under"

The owner's correction: *"Half under is not consistent with 95 % under. use 50% under and 95 % under."*
The rationale generalises — a pair of percentile labels must be written in the same register; a word and a
percentage side by side read as two different measurements.

Final table: `| Page type | Requests | 50 % under | 95 % under | Slowest |`, units in every cell
(`0.28 s`), gloss above: *"Times in seconds. 50 % under: half the requests finished faster than this.
95 % under: only 5 % were slower. Slowest: the single worst request."*
(`perf_report.py`, `latency_table()`.) Pages over ~1 request per row also need the table wide enough that
the gloss does not wrap awkwardly — the note is a single paragraph, not a table cell.

## Why table URLs were not highlighted in the dashboard layout

The performance report uses `layout: "dashboard"`; the management report uses `layout: "classic"`. Only
the classic theme rendered addresses. Two independent causes, both in `theme-report.typ`:

1. **Inline code drew a near-white chip on white paper.** The dashboard's `show raw.where(block: false)`
   used `fill: paper` (`#f7f9fc`) instead of the classic theme's `code-fill` (`#dbe4ee`). Present in the
   PDF, invisible to the eye.
2. **Card log tables never saw the raw show rule.** `_card()` printed its `logs` rows as
   `..lg.at("rows").flatten().map(x => text(size: 8.6pt, x))` — plain `text()` with no code markup — so
   there was nothing for a `raw` rule to style. Data tables were fine: `data-table()` sets its own
   `show raw.where(block: false): it => code-chip(...)` with a size proportional to the cell text.

Fixes: the dashboard now uses `code-chip(it, 1.06em, (x: 2pt, y: 1.2pt), 2pt)` like the classic theme, and
card log-table cells classify their string: addresses (URL, path, IP) get the chip; plain words
("no referer", "crawler", "browser") stay bare. That keeps the chip meaningful — it marks *this is an
address*, it is not decoration.

## Reusable check: count the chip colour in the rendered page

Visual inspection of a 40-page PDF misses this class of bug. Rasterise the page and count exact pixels of
the chip fill instead — `#dbe4ee` for `code-fill`, e.g. with Pillow on a PNG of the page:

| page | chip px before | after |
|---|---|---|
| card page (Legacy `/service/`) | 0 | 995 |
| card page (login probes) | 0 | 1759 |

A count of 0 next to visible-looking tables is proof the style never applied, and it is a cheap
acceptance criterion for any future theme change. Same technique proved the classic theme was already
correct (its 127 px baseline) and that a test page's `code-fill` was absent rather than merely faint.

Glyph-level detail: `code-chip` is defined at line ~85 as
`box(fill: code-fill, outset: outset, radius: radius, text(font: mono-font, ...))`; the two call sites
(403, 465) are the classic and dashboard `show` rules, and `data-table()` overrides the size for cells so
code never grows with the surrounding cell text.
