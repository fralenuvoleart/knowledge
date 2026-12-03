---
id: "11f08655-126c-405e-a32f-e2432d0dd732"
title: "Microsoft Clarity Data Export API — reusable connection for pbservices.ge (endpoint, auth, quotas, metrics)"
description: "Confirmed Microsoft Clarity Data Export API spec (endpoint, Bearer auth, numOfDays/dimension params, metric list, 10-call/day and 1–3 day quotas) and how it connects to the pbservices.ge page-load beacon for cross-referencing slow loads against script/rage-click errors."
status: "active"
created_at: "2026-11-14T14:23:11.249Z"
updated_at: "2026-11-14T14:23:11.249Z"
content_hash: "bd4d839b5fdc9822c563c0fbc39066df0c7f7dace56feee5d561809e58214850"
source_paths:
  []
session_ids:
  - "4fc1c7f8-ccd1-45d1-b9e6-b85572522162"
memory_body_ids:
  []
---

# Clarity Data Export API — reusable connection for pbservices.ge

Confirmed from the official spec (Microsoft Learn, `clarity/setup-and-installation/clarity-data-export-api`) on 14 Nov 2026. Purpose: pull Clarity dashboard data programmatically and cross-reference the `pbservices.ge` page-load beacon (slow/incomplete loads) against Clarity's script-error / rage-click / dead-click metrics, broken down by Country/Region, Device and URL.

## Endpoint and auth

```
GET https://www.clarity.ms/export-data/api/v1/project-live-insights
Authorization: Bearer <API_TOKEN>
Content-Type: application/json
```

- The token is **project-scoped** — no separate project ID is passed. Generate it in the Clarity project via Settings → Data Export → Generate new API token (admin only). Token name: 4–32 chars, alphanumeric + `- _ .`, no spaces or `@ # $ % & * !`.
- Verified live: no auth → `401 Unauthorized`; a dummy bearer → `403 Forbidden`.

## Parameters

- `numOfDays` — `1`, `2`, or `3` (last 24/48/72 h since the call).
- `dimension1`, `dimension2`, `dimension3` — up to three of: Browser, Device, Country/Region, OS, Source, Medium, Campaign, Channel, URL.

## Metrics returned

Traffic, Popular Pages, Scroll Depth, Engagement Time, Dead Click Count, Excessive Scroll, Rage Click Count, Quickback Click, Script Error Count, Error Click Count, Browser, Device, OS, Country/Region, Page Title, Referrer URL. Responses are in UTC.

## Quotas and limits (the important constraints)

- **10 requests per project per day**.
- Data covers only the **previous 1–3 days**.
- Max **1000 rows** per response, **no pagination**.
- Errors: `401` missing/invalid/expired token · `403` token not authorized · `400` invalid params · `429` daily limit exceeded.

So this is a daily snapshot, not a deep historical export — budget the 10 calls carefully and target specific country/device/page breakdowns rather than broad pulls.

## Where the token lives

Intended storage: `~/.config/dsh/credentials.env` (mode 600, same file as the other credentials) as `CLARITY_API_TOKEN`. The value was not yet pasted at the time this record was written — the token itself must never be echoed, quoted, or written into memory/documents; keep only the pointer to its location.

## Use case tied to the beacon

The `pbservices.ge` beacon fires `started` (head ran), `finished` (DOMContentLoaded, `c=1` if end marker arrived / `c=0` if HTML cut), `hidden` (tab switched before finish), `abandoned` (page left before finish). The Clarity breakdowns let us join, for the same country/device/URL: slow/incomplete beacon loads vs Clarity Script Error / Error Click / Rage Click / Dead Click counts. A coincidence of slow RU loads and script/rage-click errors on the same pages would be a direct causal link — the cross-reference the beacon data alone cannot provide.
