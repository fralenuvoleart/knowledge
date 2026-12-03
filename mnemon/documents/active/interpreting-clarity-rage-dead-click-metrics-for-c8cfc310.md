---
id: "c8cfc310-64af-426e-bf82-f15a5cd36c99"
title: "Interpreting Clarity rage/dead-click metrics for pbservices.ge — signal vs noise and the API's blind spot"
description: ""
status: "active"
created_at: "2026-11-15T00:41:31.215Z"
updated_at: "2026-11-15T00:41:31.215Z"
content_hash: "2dc89954391e2de4c60ab60f5eaf6817e8b050724b50e12d58e2cc42fe4ba7c2"
source_paths:
  []
session_ids:
  - "85dc6bed-bce1-4a60-b257-0beefc8c4c29"
memory_body_ids:
  []
---

# Reading Clarity click metrics for pbservices.ge

Interpretive rules established 14–15 Nov 2026 while cross-referencing the page-load beacon with Clarity session data. This extends the API-spec record `11f08655-126c-405e-a32f-e2432d0dd732` and the beacon record `0c610373-6850-42b8-a197-f3d43f2bccfc`; it only adds how to *read* the click counts, not the endpoint or quotas.

## Rage clicks are the signal; dead clicks are mostly noise
- **Rage click** = Clarity's term for clicking the *same element* several times rapidly. It is frustration on one specific thing (a button/link that isn't responding), not random reading. Treat rage-click counts as meaningful.
- **Dead click** = a *single* click that produced no response. This can be a broken element, but it is often a user clicking whitespace/text while reading. Do not treat raw dead-click totals as evidence of broken UI — the majority are noise.

## The Export API gives counts, never the element
- The Data Export API returns rage/dead-click counts broken down by page/country/device only. It does **not** say *which* button or link was clicked. Element identity lives only in the dashboard click-map and session recordings (requires a signed-in browser).
- Consequence: a rage-click cluster on a page with no form (e.g. a blog post) points at a *global* element — navigation submenus or the "Get in touch" header CTA — not a form control.

## Pull after midnight UTC for a complete day
- A partial-day pull can over-concentrate the page distribution and produce a wrong "all on one page" conclusion. Observed 14 Nov: a mid-day pull showed all rage clicks on one page; the full day split them across three. Always pull after midnight UTC so `numOfDays=1` covers the whole day before drawing page-level conclusions.

## Daily quota is shared
- The 10-calls/day limit is per project, so it is shared across every agent/tool using the same token. On "Exceeded daily limit", budget the remaining calls or wait for the reset.
