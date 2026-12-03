---
id: "04b1018b-5e22-4da4-bdd1-d9f8ced33073"
title: "Blockquote spacing in report PDFs — 2pt lead-in, consecutive notes merged into one quote block"
description: "Settled vertical rhythm for `>` quotes in the report-export Typst pipeline: quote after body text gets a 2pt top gap, a quote under a heading stays unpadded (section lead), and consecutive quotes must merge into one quote block with paragraphs instead of stacking block gaps."
status: "active"
created_at: "2026-11-21T12:46:38.318Z"
updated_at: "2026-11-21T12:46:38.318Z"
content_hash: "cd5a833af7b779aa4b41637688807b23a4b29cb7a66ac9c34cdb63f54d4ab0cd"
source_paths:
  - ".agents/skills/report-export/scripts/md_to_typst.py"
  - ".agents/skills/report-export/scripts/themes/report.typ"
  - ".agents/skills/report-export/tests/test_md_to_typst.py"
session_ids:
  - "b9f4f3f1-2a0a-4be6-8e09-7bd4e0b6af2e"
memory_body_ids:
  []
---

# Blockquote spacing in report PDFs

Settled while fixing the 2026-11-20 performance report for `pbservices.ge`
(`/home/francesco/Documents/Reports/pbservices.ge/kinsta-logs/`, built through the `report-export`
skill). Three correction rounds, each measured in the rendered PDF rather than eyeballed. Extends the
typography decisions recorded in `e09df40d-dc5a-4732-9e73-a0c8485ac4f9` and
`bb3d6fb0-724c-4f9c-a1cd-1a38da055659` (chip styling in the same theme).

Files: `.agents/skills/report-export/scripts/md_to_typst.py`,
`.agents/skills/report-export/scripts/themes/report.typ` (themes dir confirmed at
`/home/francesco/code/automations/.agents/skills/report-export/scripts/themes`),
`.agents/skills/report-export/tests/test_md_to_typst.py`.

## The three states

1. **Glued** — the dashboard theme had `above: 2pt` on a quote, invisible at body size, and the
   converter emitted the quote with no padding of its own. A note under a table touched the line above.
2. **Hole** — adding `#v(8pt)` inside the quote block fixed the glue but opened a visible gap; 3pt was
   still "way too much".
3. **Settled** — the real cost was structural, not the padding value: two adjacent `>` blockquotes
   became two `#quote(block: true)` blocks, so each paid block spacing *and* paragraph height.

## The rules

- **A quote after body text** gets a small top gap (2pt) *inside* its block, so the gap survives the
  block; the theme alone cannot express it.
- **A quote directly under a heading** stays unpadded — there it is the section lead, not a note.
  The converter branches on `prev.startswith("#")`.
- **Consecutive quotes are merged into one quote block with two paragraphs**, so the space between
  them is normal paragraph spacing instead of two stacked block gaps.
- Theme side: `show quote` uses `above: 8pt, below: 9pt` (`quote-rule = rgb("#d0d0d0")`) in the
  dashboard theme; `md_to_typst.py` owns the per-block lead-in.

## How it was verified

Word boxes from `pdftotext -bbox` XML, comparing `yMin`/`yMax` of the note against the line above
(`pdftoppm` crops for the visual check). Measured outcome of the settled state: 2pt gap above the note
block, 14.7pt between the two notes (normal paragraph spacing), stack height 24pt — down from 36.7pt
with separate blocks. Test `test_a_quote_after_body_text_gets_a_top_gap_not_a_heading_lead` guards it;
`test_md_to_typst.py` 22/22 and `seo/check.sh` → ALL GREEN at build `81bb3ced`.

## Lesson that transfers

For dense PDFs, tune the *structure* (merge repeated blocks) before tuning a point value; and measure
in the PDF, because a converter directive and a theme `above:` are absorbed differently by Typst.
