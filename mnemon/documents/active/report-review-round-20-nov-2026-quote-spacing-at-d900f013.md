---
id: "d900f013-9762-454e-8b9a-c5424b6b9ff4"
title: "Report review round, 20 Nov 2026 — quote spacing at theme level, and card_logs evidence-table row ordering (kinsta-logs)"
description: "Two owner corrections from the 2026-11-20 pbservices.ge performance report: the final blockquote vertical rhythm (6pt above after body text, none after a heading, 6pt below; consecutive `>` paragraphs are paragraphs of one quote, never one note patched with a line break) and the contract for card_logs tables (fixed group order URL → Client → User-agent → Referer, requests descending within a group, \"no referer\" sorted as a member of the Referer group, \"…\" total rows removed into the note). Supersedes the 2pt figure in 04b1018b on the padding value; extends 7eb3246b and 025170f3."
status: "active"
created_at: "2026-11-21T13:19:20.428Z"
updated_at: "2026-11-21T13:19:20.428Z"
content_hash: "94ba5ba3be930aed5af9ec10f23d786c065b39904facae831662ca9ec982c57f"
source_paths:
  []
session_ids:
  - "2f6d330c-240a-4d5e-ac0e-dde5bb746705"
memory_body_ids:
  []
---

# Report review round — pbservices.ge performance report, 2026-11-20

Repo `~/code/automations`, skills `.agents/skills/report-export/` (rendering) and
`.agents/skills/kinsta-logs/` (evidence tables). Report under review:
`~/Documents/Reports/pbservices.ge/kinsta-logs/` (`PDF/` and `MD/`, file
`report_pbservices.ge_live_20261120_performance`).

Both items came from owner inspection of the rendered PDF, and both were fixed at the shared
rule — not at the one place the owner happened to notice. Related records:
`04b1018b-5e22-4da4-bdd1-d9f8ced33073` (earlier blockquote settlement — its 2pt value is
superseded here, its "merge consecutive quotes into paragraphs" structure stands),
`025170f3-d6bb-4b99-9f0c-18e48d14243e` (same principle: style edits belong in the template, not the
report builder), `7eb3246b-2a06-4807-a432-dec1c5216936`.

## 1. Blockquote vertical rhythm — one rule, three states

Files: `.agents/skills/report-export/scripts/md_to_typst.py` and
`.agents/skills/report-export/scripts/themes/report.typ`.

Symptom sequence, each reported against a different page — which is what made the per-page patching
wrong:

1. Page 1: the note block was glued to the paragraph above it.
2. A single note was "fixed" by inserting a line break. That was a **use-case patch**: it collapsed
   every consecutive `>` run in the appendix into one glued block, and left a table title
   ("Abandon before load") stuck to the note above it. Owner rejected the approach explicitly —
   consistent theme-level patches, not per-use-case ones.
3. Reverted to one structural rule that holds everywhere.

Final rule:

| Position | Behaviour |
|---|---|
| Quote after body text | 6pt gap above (13.3pt line distance vs 9.3pt when glued) |
| Quote directly under a heading | no gap above — there it is the section lead |
| Consecutive `>` paragraphs | each stays a blockquote; the run is one quote block whose paragraphs use normal document paragraph spacing (12.3pt between the two page-1 notes) |
| Below a quote | 6pt, so a following table title or heading cannot stick to it |

Verified in the PDF, not by eye alone: appendix page 12 shows all four paragraphs of the Data
sources / All anomalies notes separated and "Abandon before load" clear of the note; page 1 keeps the
gap before "Visitor data…". `test_md_to_typst.py` 23/23, `seo/check.sh` ALL GREEN, build `e2b7f845`.

Transferable lesson: when one visual defect appears on several pages, the patch belongs where the
blocks are produced (converter/theme), and the test must guard the *category* (quote after text, quote
after heading, consecutive quotes), not the single occurrence.

## 2. `card_logs` evidence tables — group order and sorting

Function `card_logs` in `.agents/skills/kinsta-logs/scripts/perf_exec.py`; per-group source lists come
from `perf_metrics.ranked()` (count descending, ties by value). These tables are not sorted by one
criterion — they are **one small table per signal with four stacked groups**, the group name in the
first column, so the Requests column is intentionally not monotonic.

Contract as finally settled:

- Group order is fixed: **URL → Client (IP) → User-agent → Referer**. A Referer row with 67 requests
  legitimately sits below a URL row with 2.
- Within a group: **requests descending, ties A–Z**.
- **"no referer" is a member of the Referer group and must be inside the sort** — the bug was
  appending it after sorting, so the owner saw `magento_version 1` above `no referer 67`. After the
  fix: scanner table 67 / 1; page table 56 / 9 / 2 / 2.
- The blank "… N distinct URLs" / "… N distinct clients" total rows were removed; their counts moved
  into the note line: "68 requests across 38 URLs from 4 clients; the busiest URL had 2 · 68 via PHP".
- Guarded by `test_referer_rows_are_sorted_by_requests` in
  `.agents/skills/kinsta-logs/tests/test_actionable.py`; `seo/check.sh` ALL GREEN, build `2820ab76`.

Still open (owner had not answered): whether each table needs the one-line caption "Grouped by type;
within a type, most requests first." — he found the ordering confusing before discovering the sort
bug, and the note-line remedy was proposed but not accepted.
