---
id: "5fca9aae-a483-4ab9-93f5-46fa37ff8674"
title: "pbservices.ge Summary tab: rewriting inside Google Sheets Tables, and the colour-gradeable delta convention (Nov 2026)"
description: "Why the pbservices.ge Summary tab broke after the owner converted ranges to Sheets Tables (tables take the row above the headers, inventing Column 1–N headers; unpadded rewrites leave stale cells), the rebuild that fixed it, and the owner's rule that every delta is one plain one-decimal number so a colour scale works."
status: "active"
created_at: "2026-11-10T10:26:33.432Z"
updated_at: "2026-11-10T10:26:33.432Z"
content_hash: "8774e34f8a53baa197498d4810c954a489dbc0a3908ceaea51e6530437ead4ee"
source_paths:
  []
session_ids:
  - "18208569-c050-4aef-9e03-01695d906b4d"
memory_body_ids:
  []
---

# Rewriting a tab that the owner has converted to Sheets Tables

Follow-up to `00483286-2497-4302-8cef-e08b9b442dfd` (the five-tab pbservices.ge workbook) and
`730a7380-6c6f-4262-a568-7a2b38a6e9fc` (Sheets Table column type overrides cell number format). This
records a second, different table behaviour, hit while adding the AI Assistant row and the missing
delta columns to the `Summary` tab.

Window for every figure below: 28d 11 Oct–7 Nov 2026 vs previous 28d 13 Sep–10 Oct 2026, GSC
`https://pbservices.ge/` plus GA4 property `353738640`, cut at the GSC finalisation boundary.

## The failure

The owner converted ranges to tables **before** the rewrite landed. A Sheets Table claims the row
*above* the intended header row as its header, so Sheets renamed the dimension cells `Column 1 … Column 4`.
The API write then pushed new content one row down: a stale `Column 1..4` header survived at row 6 and
old segment values sat in columns E–H of the channel block, producing a Summary that contradicted
itself row by row.

Two mechanics, both confirmed by reading the tab back after the bad write:

1. **Table header = one row above the data you think you wrote.** If the table frame starts where your
   header should be, the header lands on the first data row and everything shifts.
2. **A rewrite only overwrites the cells it names.** Rows written four columns wide left the previous
   eight-column content alive underneath. Padding every row to the table's full width is what actually
   removes a stale cell; blanking the range first is not enough on its own if the table is wider.

Fix that worked: rebuild the block so headers sit exactly on the table header rows, pad every emitted row
to eight columns, then read the range back and grep for `Column ` and for text that should not be there.

## Final Summary layout after the rebuild

| Rows | Block |
|---|---|
| 6–13 | Site KPIs, all languages (Impr, Clicks, CTR, Avg position, organic sessions, conversions, CR) |
| 17–22 | English pages, position 2–20 |
| 25–28 | Segments by page language (English/Russian/Armenian/Chinese) |
| 30–38 | Channels, same 28d (AI Assistant, Paid Search, Organic Search, Direct, Referral, Organic Social) |
| 40–46 | Where the conversions are, 28d organic |
| 48+ | "What to look at" prose |

The AI Assistant channel row is owner-requested and belongs first in the channel block: 170 sessions,
36 key events, 18.8% CR, against 2.0% for Organic Search. It is a different population from the GSC
generative-AI report (arrivals vs appearances) — see `00483286-2497-4302-8cef-e08b9b442dfd`.

Still plain (not tables): the channel and page blocks. If they are converted later, they must be
realigned the same way — and not moved afterwards, or the one-row offset returns.

## The delta convention (owner's rule, reusable)

The owner asked for deltas that "contain only consistent numbers, so I can colour grade it at a glance".
Concretely, for every Summary-style block:

- **One decimal, plain number, same unit in every cell of the delta column** — `-1.7`, `4.4`, `6`, `-7.5`.
- **No mixed strings**: no `+2`, no `+0.06pp`, no `-0.6` in the same column as percentages.
- **Position is expressed as inverted percent change** (prev minus now, as a percentage), so positive
  always means improvement and the colour scale is readable in one direction on every row.
- Current and previous values stay as their own columns; the delta column is only ever the percentage.

Every metric in a per-metric block gets its delta immediately after its pair
(`Impr 28d | Impr prev | d Impr | Clicks 28d | Clicks prev | d Clicks | …`), including CTR, sessions and
CR in the Pages tab, where they had been missing.

## Data caveats carried by this tab

- `/services/bank-account-georgia/` is internally inconsistent (clicks 18 → 33 while organic sessions
  191 → 111 and conversions 28 → 18). Check for a URL or tracking change before reading it as a trend.
- 98 of the 116 English band pages produced zero organic conversions in 28 days; reach is not the
  constraint, the middle of the funnel is.
