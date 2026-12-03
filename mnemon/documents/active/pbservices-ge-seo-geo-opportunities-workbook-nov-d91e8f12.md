---
id: "d91e8f12-8825-4df8-b4b7-33149660a70b"
title: "pbservices.ge SEO/GEO opportunities workbook (Nov 2026) — the business-priority exception, the two-table layout, and Docs/Sheets delivery mechanics"
description: "Seventh pbservices.ge follow-up: why a prize-ordered ranking must carry a labelled business-priority exception (individual entrepreneur, included despite 4.2 prize), the individual-entrepreneur topic split across two URLs, the delivered workbook layout (14-row page ranking + 16-row keyword table, never summed), and the Docs/Sheets delivery mechanics — plain-text connector vs Docs API styling, service account cannot create Drive files, header-row-above-data reading defect."
status: "active"
created_at: "2026-11-11T07:39:09.877Z"
updated_at: "2026-11-11T07:39:09.877Z"
content_hash: "52da299c3f87bf271db7a3bd677135c1057271cd53e0389f0a1c9d921428ba8e"
source_paths:
  - "Documents/Reports/pbservices.ge"
session_ids:
  - "7ea7a0b4-4a90-4490-bc36-2d7a1b735abd"
memory_body_ids:
  []
---

# What survives from the delivery pass

Seventh pbservices.ge follow-up. The analysis itself is owned by:

- `102697e2-76d8-484c-8cc2-4b93e3c479ad` — why service pages vanished, CTR-gap vs top-3-prize levers, page→keyword mapping, the Docs-API permission walls
- `2bf76dbe-ea37-4ffd-9b57-bcc2d22cae2f` — the prize formula as published, its stated limits
- `a4699bd5-2dcf-46a1-8fb6-bd7d21b1345e` — measured CTR curve, sort-key comparison

This record covers only what the delivered artifact added: one user requirement that changes the
ranking's contract, one page-level structural finding, the final table layout, and the delivery
mechanics that cost the most time.

Window: GSC 28d = 11 Oct – 7 Nov 2026 (comparison 88d = 12 Aug – 7 Nov 2026). GA4 `353738640`.

## 1. A prize-ordered ranking needs a labelled exception row

User requirement, verbatim in intent: *"Even if not ranking well, yet, we must include the individual
entrepreneur pst/service and keyword."*

The first rebuild still dropped it. Sorting purely by prize put `/blog/official-holidays-georgia/`
(11.8) at rank 13 and pushed `/services/individual-entrepreneur-georgia/` (4.2) to 14 — and the
14th row was outside the write range, so it silently disappeared from the sheet. Lesson: **when a
stakeholder names a page that must appear, an implicit rank in a sorted list is not inclusion.** Give it
an explicit row plus a lever/note cell saying why (`Business priority: included regardless of score`),
and verify the written range actually contains it.

The page's real numbers, for reuse: 1,347 impressions, position 8.9, CTR 0.45%, 19 organic sessions,
0 conversions in 28d, prize 4.2 leads. Low score is a demand artefact, not an importance judgement —
the model can only price what little demand it sees.

## 2. The individual-entrepreneur topic is split across two URLs

Surfaced only because the page was forced into the list:

- `/services/individual-entrepreneur-georgia/` — position 8.9, 1,347 impressions
- `/blog/individual-entrepreneur-registration-in-georgia/` — position 16.7, 703 impressions

Neither holds the ranking and the article is not feeding the service page. Recommended action, now in
the deliverable: make the service page the target, fold the article in or link it hard, re-measure after
four weeks. This is the general pattern for the site — blog and service pages compete on the same
commercial query instead of the blog feeding the service page.

## 3. The delivered workbook: two tables, never summed

Google Doc "PBS SEO/GEO Keyword Analysis" (owned by the user, written by the service account) plus a
Sheet tab `SEO/GEO opportunities`. Tab layout:

| Range | Content | Columns |
|---|---|---|
| `A1:I15` | 14-row page ranking | Rank, Page, Keyword(s), Impr 28d, Pos, CTR %, CR %, Prize leads/28d, Lever |
| `A16:A19` | scoring notes | notes incl. "rank 14 is a business-priority exception" |
| `A20:H38` | 16 keyword rows (88d) | Keyword, Target URL, Clicks, Impr, Pos, CTR, Est conv, Note |
| `A39` | caveat | 88d keyword window; brand terms excluded |

The `Lever` column is the part that makes the table actionable rather than a scoreboard: each row
states its fix — `Snippet: 1.19% vs 4.5%`, `Rank: position 16.9`, `Demand: only 1,254 impressions`,
`Intent mismatch: portal query`, `URL misspelled "gerogia"`. Without it every row looks the same.

Page rows and keyword rows overlap (one page serves many keywords) and must never be added together;
the workbook states this twice, above and below the tables, because it is the easiest way to
double-count the whole deliverable.

## 4. Delivery mechanics (the expensive part)

- **The connectors' Docs write is plain text only** — no headings, bold or lists. Restyling needs a
  direct `docs.googleapis.com` call with the service account's own token: `batchUpdate` with
  `updateParagraphStyle` (HEADING_1 for the title, HEADING_2 for the six section labels),
  `updateTextStyle` on the page-path runs, and `createParagraphBullets` for the action list. 22 requests
  applied in one pass over 53 document elements. Mapping elements by reading `documents.get` and
  matching paragraph text is more reliable than assuming paragraph indices.
- **A service account cannot create a file in the user's Drive** — `documents.create` returns
  `403 The caller does not have permission` even with the Docs API enabled. Same class of blocker as
  the Sheet, which only worked once shared. The reliable path: user creates a blank Doc/Sheet and shares
  it as Editor with the service account; then read, write, and style through the API. Distinguish this
  from `403 ... API has not been used in project` — the second means enable the API, the first means
  share the file.
- **Reading the Sheet's existing `Keywords` tab off by one** produced a wrong keyword table twice: the
  first data row is `individual entrepreneur georgia`, and reading one row low dropped it. Read the
  actual `values.get` range and print the first data row back before building on it.
- **Write ranges are not self-checking.** `values.update` reports `updated: N` for whatever it wrote;
  always re-read the written range and confirm the expected last row is present (the rank-14 loss above,
  and a 17-vs-18-row keyword table, both came from this).

## 5. Caveats carried into the deliverable

Prize is a ceiling, not a forecast. Metrics are GSC 28d unless labelled 88d; CR is GA4 organic sessions
landing on the page. The cost-of-living article is the site's most-visible page and converts zero
(17,541 impressions, 208 clicks, 82 organic sessions, 0 conversions in 28d and 0 in 88d) — it is the
strongest argument in the whole analysis that the bottleneck is the funnel, not the traffic.
