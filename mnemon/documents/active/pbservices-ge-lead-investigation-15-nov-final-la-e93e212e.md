---
id: "e93e212e-f012-42b3-be87-033117e0e85f"
title: "pbservices.ge lead investigation — 15 Nov final layer: conversion-collapse verdict and systemic JS-independent fix"
description: ""
status: "active"
created_at: "2026-11-15T14:37:14.565Z"
updated_at: "2026-11-15T14:37:14.565Z"
content_hash: "de4bbfa789df8de72f8714f8ac4bcb67709eaab326cc20169493f7dd74241149"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md"
session_ids:
  - "5c2abd68-c0c3-4535-a916-1d603eee57be"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — conversion-collapse verdict + systemic fix (15 Nov 2026)

Fourth and final refinement of the lead-investigation chain. Refines the anomaly-day verdict in
`f26db2d0-a550-4639-96e5-549aad5625b2` / `b68103b6-d414-4abd-8e29-43c709448a7c` and the mechanism
findings in `8c52265c-76fa-4175-b0bd-a5a4867f72c0`. It adds the **"conversion collapse"** classification
of the low-lead days, an honest **correlation-status table** of what the data can and cannot check, and a
**systemic fix list** (make the form and its conversion signal independent of page JavaScript), instead of
"monitor it". Updated artifact: `~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md`.

## Low-lead weekdays — two proven causes, not chance

Of the 6 genuinely anomalous low days (24 Apr, 8 May, 9 Jun, 24 Jul, 10 Aug, 6 Nov):
- **3 are conversion collapses — site-side, not demand:** 24 Jul, 10 Aug, 6 Nov had normal traffic
  (~300 clicks) but only 6–7 leads instead of ~17. Visitors arrived but did not convert.
- **3 are data-blind:** 24 Apr, 8 May, 9 Jun have no traffic data at all (only the Monday lead count),
  so no correlation can be checked for them.
- The 3 Google Ads-off days (23 Sep, 26–27 Oct → 5 leads each) remain a separate cause.

## Correlation status — what was checked vs what the data blocks

| Correlation | Status | Result |
|---|---|---|
| Organic vs PPC | checked | Google Ads clicks halve on low days (55 vs 106); organic flat (195 vs 196) → PPC is the variable |
| Russia vs other | checked | RU 46% on anomaly days vs 44% normal — no over-representation |
| EN vs RU pages | checked | mixed (RU falls more on 2 low days, EN on 3) — no clean signal |
| Google Paid vs Yandex Paid | partial | Yandex exports start 15 Aug; 5 of 6 anomaly days precede them (only 6 Nov comparable) |
| Provider throttles | blocked | throttle signal lives in the beacon, which exists only 12–14 Nov — no low day inside it |
| Slow vs fast pages | blocked | same — beacon does not cover the low days |
| Server flushes | blocked | flush log covers 11–15 Nov only; no flush on 6 Nov |

The reason several checks "made nothing" is coverage, not effort: traffic/technical data (Google Ads from
Jul, GSC from Jun, Yandex from Aug, beacon and logs from Nov) does not reach back to the Apr–Aug low days.

## Systemic fix — remove the failure, don't just log it

The five concrete changes, in the document's section 3:
1. **Form must work without JavaScript.** WS Form builds its fields with JS; on a stalled page there is no
   form. Use a server-rendered form with a plain-HTML submit fallback.
2. **Conversion signal from the server, not page scripts.** Fire `wp_remote_post` (server-to-server) from
   the PHP submit handler so the signal cannot be throttled/stalled by the visitor's page. This also repairs
   Yandex campaign 118620449 (whose JS-dependent count under-reported 21 enquiries and triggered the −87%
   impressions cut).
3. **Shorten the critical path:** inline critical CSS/JS, load menu/form scripts right after the header, cut
   the 722 KB page weight.
4. **Fix the WS Form load-order bug:** un-defer jQuery, serve `ws_form_settings` as a real file (not a
   `defer` `data:` URL).
5. **Russia:** serve the stalling scripts from a non-Cloudflare host (or merge them) so the throttle cannot
   blank the form.

Daily logs + form events are only **verification** that the fix held on the next low day — not the solution.
