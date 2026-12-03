---
id: "730a7380-6c6f-4262-a568-7a2b38a6e9fc"
title: "Findings register — Finding header approved, IDs renumbered 1–18, and the Sheets table date-time column quirk (Nov 2026)"
description: "Closes the open rename question left by aedbdced (header is now `Finding`, no canonical alias), records the four blanked Description cells, the ID renumber to 1–18 after rows were reordered, and the Google Sheets Table column-type quirk that overrides cell number format on `Last checked`, plus the write-by-ID rule this pass broke."
status: "active"
created_at: "2026-11-08T01:37:58.518Z"
updated_at: "2026-11-08T01:37:58.518Z"
content_hash: "852a4454fd54414724256af1a37ce95203fffa31f3101ac187002f1da63b9546"
source_paths:
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "5bfe684a-a5ec-493d-8c88-b6296a9674ab"
memory_body_ids:
  []
---

# Findings register — rename settled, IDs renumbered, date column explained

Successor to `aedbdced-5096-4273-99db-d77b45d7a8f5` (column contract) and
`de296628-165e-437c-b98a-3fe5ac724a63` (Evidence column). Both still stand; this pass
closes the rename question that `aedbdced` left open and records what changed in the sheet.
Sources: `specs/kinsta-performance-merge.md` (updated), the owner's `Findings` sheet.

**Status: applied in the sheet and in the spec, on the owner's instruction. Nothing needs approval.**

## The rename is settled — `Finding`, and no alias

`aedbdced` left "Issue identified → Finding" as a proposal. The owner accepted the header change
and explicitly refused the alias: **no canonical registration, no accepted synonym.** The header is
`Finding` and that is the only name. Rationale that won, in the order it was argued:

1. Not every row is a problem — row 15 is normal behaviour, row 18 is "not performance", row 17 is
   closed. "Issue" states a verdict the evidence does not support.
2. The system already says `finding`: `findings.json`, `analyst_findings.json`, the evidence gate,
   the register itself. A second noun for one object drifts.
3. Shorter header on a table read hundreds of times.

## Description fillers blanked (the optional-column rule, now exercised)

Four rows have an empty `Description` because each would only restate its title:
`Slow uncached renders`, `301 redirects answered by WordPress`, `Cache fall-back to files instead of
Redis`, `404 on missing fonts`. The other 14 keep text. This is the practice `aedbdced` prescribed
("blank is honest; filler is noise") — it is now visible in the sheet, so a future run must not
"helpfully" refill those cells.

## IDs renumbered 1–18

The owner reordered rows (Slow Post Editor moved into the P0 group, promotion to P0 kept as his
decision). The ID column did not travel with the findings, leaving **no 5 and two 6s**. On his
instruction the IDs were renumbered 1–18 in the current row order, because nothing referenced them
yet. Consequence for later runs: **ID is positional in the sheet but must be treated as the stable
key** — read the id-to-finding mapping at the start of every pass instead of trusting a remembered
number.

## Why `Last checked` would not take `HH:mm dd/mm/yyyy`

The Findings range is a **Google Sheets Table**, and its `Last checked` column carries a **DATE_TIME
column type**. The table owns the display format, so cell-level number formats are ignored — which is
why an API `numberFormat` write applied to a cell inside the table did nothing, while the identical
write to a cell outside the table worked.

Observed behaviour, tested both ways:

| Typed | Result |
|---|---|
| `09:04 08/11/2026` | survives verbatim, stored as **text** |
| `08/11/2026` | parsed as a date, re-displayed by the table as `8/11/2026 0:00:00` |

So a time-first string survives; a bare date does not. `pattern 'HH:mm dd/mm/yyyy'` and
`'hh:mm dd/mm/yyyy'` both came back stored as `{'type': 'DATE_TIME', 'pattern': 'M/d/yyyy H:mm:ss'}`
while the cell was inside the table.

The clean fix, offered to the owner and awaiting his choice: set that table column's type from
Date-time to **Text** in the UI, losing date sorting but making the column text by design. Until then
`Last checked` holds time-first strings (row for `Bot bursts` reads `00:00 08/11/2026`); the machine
timestamp lives in the JSON register, tied to the run that measured it, so the sheet column is human/
report-facing only — but still worth keeping, because it stops a stale P0 reading as current.

## The rule this pass broke, restated

Two writes went to the wrong cell because they were made **by row position without re-reading the
sheet first**: one blanked a real Description on `PHP threads limit reached` (restored), one overwrote
the owner's `Last checked` value on `Bot bursts` during a format probe. Sheet rows move between reads —
read at the start of the write and resolve columns by **header name**, then write by ID.
