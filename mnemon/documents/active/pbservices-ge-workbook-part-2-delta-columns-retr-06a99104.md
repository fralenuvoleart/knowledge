---
id: "06a99104-7581-4572-98b7-61a95f33df33"
title: "pbservices.ge workbook, part 2: delta columns retrofitted across Summary bottom blocks, Segments and Keywords (10 Nov 2026), plus what the new deltas exposed"
description: "How the pbservices.ge Google-Sheet report got a delta after every metric pair on the Segments tab (22 cols), Keywords tab (20 cols, previous 88d joined for page CR) and the three Summary bottom blocks, the windows and estimate formula behind each, and the findings the deltas surfaced: a −87k-impression query with improving position, Armenian conversion collapse, and a calendar-page URL change that invalidates keyword CR deltas."
status: "active"
created_at: "2026-11-10T10:31:36.870Z"
updated_at: "2026-11-10T10:31:36.870Z"
content_hash: "eda4c3cddae9512b35ab4bc9df3a10ad846ef4842a90323e403d6ef32edca3c6"
source_paths:
  []
session_ids:
  - "c818d492-5ea5-49d9-b65f-ba58fc32536c"
memory_body_ids:
  []
---

# Delta columns across the whole pbservices.ge workbook

Second follow-up to `5fca9aae-a483-4ab9-93f5-46fa37ff8674` (Summary-tab table rewrite and the
one-decimal, colour-gradeable delta rule) and to `fdb4c1e3-cc54-419d-804d-e1ba25894230` (the 28d
band report that owns the metric definitions). Read those before reusing any figure.

The owner's follow-ups were one sentence each — *"keyword and segment tabs dont have delta cols"*,
*"also in summary at the bottom, some tables dont have deltas"*. The outcome is a workbook rule:
**every metric carries a delta cell immediately after its current/previous pair**, padded to the
block's full width so no stale cell survives underneath.

## The column standard that emerged

Same order in every tab, so a reader moving between tabs does not re-learn the layout:

`Metric | value 28d | value prev | d Metric | next metric …`

Deltas are one-decimal plain numbers in the metric's own unit — counts as counts, rates as `pp`,
position as *inverted* percent change so positive always means "moved up". That inversion is what
makes one colour scale work across every row; see `5fca9aae` for the failure that made it necessary.

| Tab | Cols | Delta cells added |
|---|---|---|
| Segments | 22 | d Impr, d Clicks, d CTR pp, d Pos, d Sess, d Conv, d CR pp |
| Keywords | 20 | d Clicks, d Impr, d CTR pp, d Pos, d CR pp, d Est conv |
| Summary bottom blocks | 8 | d Impr % / d Clicks % / d Conv % (segments), d Sess % (channels), d Conv % (pages) |

Block layouts written back:

- **Segments** — `Segment · Impr 28d · Impr prev · d Impr · Clicks · prev · d Clicks · CTR · prev · d CTR pp · Pos · prev · d Pos · Org sess · prev · d Sess · Conv · prev · d Conv · CR · prev · d CR pp`.
- **Keywords** — `Keyword · Clicks 88d · prev · d Clicks · Impr · prev · d Impr · CTR 88d % · prev % · d CTR pp · Pos · prev · d Pos · Landing page · CR 88d % · prev % · d CR pp · Est conv 88d · prev · d Est conv`. Header row carries the window definition; a footnote explains that est conv is an estimate and that a keyword whose landing page changed will show a CR delta driven by the page swap.
- **Summary bottom blocks** — segments get `Segment · Impr · d Impr % · Clicks · d Clicks % · Conv · d Conv % · CR %`; channels get `Channel · Sessions · d Sess % · CR %`; pages get `Page · Conv · d Conv % · CR %`. Channels and pages only had room for one delta + CR, so those blocks are deliberately narrower than the Segments block above them.

## Why the tabs were not cheap to fix

- **Segments** carried previous impressions/clicks/CTR/position but no previous sessions or
  conversions, so the previous 28d had to be recomputed from GA4 before a delta could exist.
- **Keywords** was a single 88-day window with nothing to compare against. Fixing it meant pulling
  the previous 88d (16 May – 11 Aug 2026), re-joining page-level organic CR for *that* window, and
  recomputing `est conv = GSC clicks × organic CR of the landing page`, brand terms excluded.
- **Summary channels** needed the previous 28d GA4 channel-group pull as well (previous window:
  Organic Search 6,561 sess / 200 key events, Paid Search 5,449 / 389, Direct 4,233 / 129,
  Referral 214 / 20, AI Assistant 210 / 51 → 21.4% CR, Organic Social 110 / 5).

## What the deltas exposed (28d 11 Oct – 7 Nov 2026 vs 13 Sep – 10 Oct; 88d ends 7 Nov)

| Finding | Numbers |
|---|---|
| English lost volume and conversions | 207,374 impr (+1.8%), clicks 1,409 (−3.6%), organic sessions 1,982 → 1,706 (−276), conversions 134 → 82 (−52), CR 6.8% → 4.8% |
| Russian gained clicks, lost sessions | 232,138 impr (−4.6%), clicks 3,327 (+8.5%), sessions 4,379 → 3,824 (−555), conversions 46 → 52 (+6), CR 1.1% → 1.4% |
| Armenian is the worst mover | 4,576 impr (−6.8%), clicks 74 (−10.8%), conversions 14 → 6 (−57%), CR 16.9% → 8.6% |
| Chinese is the only segment up on acquisition | 3,640 impr (+11.7%), clicks 51 (+15.9%), conversions 3 → 2, CR 5.8% → 3.3% |
| AI Assistant still the best-converting channel but shrinking | 210 → 170 sessions (−19%), CR 21.4% → 18.8%, vs Organic Search 2.0% and Paid Search 8.4% |
| Paid Search fell hardest by sessions | 3,908 (−28.3%), CR 8.4% |

Totals for the four language segments in the current window: 5,661 organic sessions, 142
conversions; previous window 6,496 and 197.

**The one movement that is not performance:** `cost of living in georgia` went from **93,403
impressions to 5,967 (−87,436)** while its average position *improved* 7.0 → 6.4. Position improving
as impressions collapse means the query stopped matching something huge, not that ranking was lost.
What it used to match cannot be told from period aggregates — it needs a week-by-week or
page-by-page pull on that single query before any action. Sibling query `cost of living in georgia
country` fell 845 → 517 impressions with position roughly flat, and `cost of living in georgia
prices` is the landing page for both, so the page itself is not obviously the cause.

## Method caveat to carry forward

The calendar page changed URL between the two 88d windows: the previous window had
`/ru/blog/proizvodstvennyj-kalendar-gruzii-2026` pulling 2,644 sessions, the current window has the
non-2026 URL. Any keyword whose landing page moved will show a CR delta that reflects the page swap,
not performance — stated on the Keywords tab so the delta is not read as a verdict.

## Operational notes

- Write-back order matters: pull the previous window *first*, then emit the full padded block in one
  update. Rewriting before the previous window exists is what produces a block of zero deltas (seen
  during this pass on the Segments tab, fixed by recomputing and re-writing the whole range).
- Because the summary blocks were re-laid out, their row offsets shifted (the three bottom blocks now
  start at row 24 and run to row 47). Re-read the tab before assuming the offsets in `5fca9aae`.
- Only ranges were used for these blocks, not Sheets Tables; if the owner converts them, re-read
  `5fca9aae` first — a table claims the row above the intended header row.
