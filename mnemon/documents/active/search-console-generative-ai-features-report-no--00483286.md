---
id: "00483286-2497-4302-8cef-e08b9b442dfd"
title: "Search Console \"Generative AI features\" report: no API surface (checked 10 Nov 2026), the 403 credentials trap, and where the pbservices.ge numbers now live"
description: "Evidence-backed finding that GSC's generative-AI performance report is UI-only in the public API (spec revision 20261108), the search-appearance dimension results, the service-account project 403 trap that makes value probes inconclusive, and the five-tab Google Sheet workbook now holding the pbservices.ge report data."
status: "active"
created_at: "2026-11-10T09:36:24.942Z"
updated_at: "2026-11-10T09:36:24.942Z"
content_hash: "5430c50f37020281cdfdf4ffdbaf933bb78b8657f55c537fe8230cff0a47d21e"
source_paths:
  []
session_ids:
  - "e9f1239b-1040-4937-960d-2f1b5c57b26a"
memory_body_ids:
  []
---

# GSC generative-AI report vs the API, and the Sheet workbook layout

Checked 10 Nov 2026 against property `https://pbservices.ge/`. Context: the GSC UI gained
**Performance on Search results → Generative AI features (Beta)**, which splits `Web` into
**Text-based** and **Multimodal**. The question was whether the API exposes it, and where the
pbservices.ge report data should live. Predecessor band-report documents (28d period-over-period etc.)
own the metric definitions; this record only adds the API finding and the artifact layout.

## 1. The beta report is not in the public API

Live discovery document, revision `20261108` (fetched the day after it rotated):

| Surface | Values present | AI-related values |
|---|---|---|
| `dimensions` enum | DATE, QUERY, PAGE, COUNTRY, DEVICE, SEARCH_APPEARANCE, HOUR | none |
| `type` / `searchType` enum | WEB, IMAGE, VIDEO, NEWS, DISCOVER, GOOGLE_NEWS | none |
| spec text | — | zero occurrences of "generative", "multimodal", "text_based" |
| API versions | v1alpha, v1beta, v2 → all HTTP 404 | v1 is the only live version |

`SEARCH_APPEARANCE` is the only dimension that could carry it (it takes free-form values the spec does
not enumerate). Queried over the full 16-month retention window it returned only:

- `TRANSLATED_RESULT` — 127,985 impressions, 9,432 clicks, 7.4% CTR, avg pos 5.7
- `FORUMS` — 1 impression, 0 clicks

No AI values. Two readings cannot be separated from the API alone: the property has no AI-feature
impressions, or the report is not wired into the API yet. Given the spec has no slot for it, the second
is the likelier.

**Practical route:** export the report from the GSC UI to CSV, then parse and add it as an extra tab.
Third-party SEO posts testing on launch day reported the same rejection of candidate values
(`AI_MODE`, `AI_OVERVIEW`, `GENERATIVE_AI`, `TEXT_BASED`, `MULTIMODAL`, `WEB_MULTIMODAL`) — consistent,
but blogs are not proof, and the live probe below failed for an unrelated reason.

**Watch item:** if Google splits the existing `WEB` type into Text-based and Multimodal, API totals may
stop matching the UI's Text-based row; which side of the split v1 reports is unknown.

## 2. The 403 trap that made live value probes inconclusive

Calling the GSC API directly with the service account from `~/.config/dsh/credentials.env` returns
`403 ... API has not been used in project 1086880365517 before or it is disabled` for **every** request,
including plain `web`. So candidate values cannot be tested that way — a rejection proves nothing about
the value. That service account's project is not the one with the API enabled; the working `search-console`
MCP server reaches the API by another route. Do not repeat the direct-probe approach and read the 403s as
evidence about enum values.

## 3. Where the numbers now live

The report data was consolidated into one Google Sheet (reached via the `connectors` MCP), five tabs,
replacing the stacked blocks that had accumulated in `Sheet1`:

| Tab | Contents |
|---|---|
| `Summary` | site KPIs (all languages), English band KPIs, language segments, top converting pages, findings — 45 rows |
| `Pages` | 50 English pages, 28d vs prior 28d, 19 columns with deltas |
| `Keywords` | 30 keywords, 88-day value estimate |
| `Segments` | English / Russian / Armenian / Chinese, both windows |
| `Read me` | windows, definitions, caveats, the API note from section 1 |

`Sheet1` carries a SUPERSEDED banner; the connectors MCP cannot delete tabs, so removal is manual
(right-click → delete in the UI). Headline the workbook leads with: clicks up 4.4% (4,654 → 4,861) while
organic conversions fell 26% (200 → 148), English band conversions −39.5% (129 → 78), 98 of 116 band pages
producing zero conversions. The `/services/bank-account-georgia/` row is internally inconsistent (clicks
18 → 33 while sessions 191 → 111 and conversions 28 → 18) and needs a URL/tracking check before anyone
reads it as a trend.

Method note: one earlier KPI table was typed by hand and was wrong (impressions 459,247 vs the real
447,728). Summary rows must be generated from the queried tables, never retyped.
