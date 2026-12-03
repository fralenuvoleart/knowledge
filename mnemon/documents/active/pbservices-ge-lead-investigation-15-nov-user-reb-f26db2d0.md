---
id: "f26db2d0-a550-4639-96e5-549aad5625b2"
title: "pbservices.ge lead investigation — 15 Nov user-rebuttal corrections: organic-led decline, not Russia"
description: "Supersedes the verdict in 8c52265c: the Nov 14 \"Russia is the one segment below baseline / throttle is the one thing losing leads\" conclusions were disproven by the owner's data-backed rebuttal and re-verified by DSH."
status: "active"
created_at: "2026-11-15T07:29:14.602Z"
updated_at: "2026-11-15T07:29:14.602Z"
content_hash: "7485461f75df6225419c1113bf3d91cafdf66f242199d68849d6def62f9d0f04"
source_paths:
  []
session_ids:
  - "e773ecf6-ffd8-42f0-8a17-6ac9230ae0f8"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — corrected conclusions (15 Nov 2026)

Supersedes the verdict in `8c52265c-76fa-4175-b0bd-a5a4867f72c0` ("Russia is the one segment below
baseline", "the Russia throttle is the one thing losing leads"). The owner re-ran
`monday_export_2026-11-15.csv` (via `monday_leads.py`) and `dsh-beacons_all.tsv`, produced a data-backed
rebuttal, and DSH re-verified every point. Corrected files:
`~/code/knowledge/projects/pbservices/lead-investigation/dsh-{findings,report,comparison}.md`.

## What changed (verified)

1. **The lead decline is organic-led, not Russia-led.** Per-weekday form-lead average (BASE → HIGH → NOW):
   `form 13.6 → 19.5 → 14.4` (back to normal; the "decrease" is the end of the Aug–Oct ad surge, not a fault).
   Google organic 5.2 → 3.5 (**−33%, biggest decliner**), Direct 1.7 → 1.3, Other 1.2 → 0.8,
   Russian-language 5.9 → 5.0. Paid channels are *up*: Google Ads 4.5 → 6.8, Yandex Ads 0.9 → 1.7.

2. **"5.9 → 5.0" is Russian-language leads, not visitors in Russia.** Monday's `Language` field
   (RU = a Russian-language lead from any country) is a different population from the beacon `country`
   field (visitor physically in Russia). Do not conflate them.

3. **Inside Russian-language leads the paid mix shifted, not collapsed:** `g_cpc_RU` 2.2 → 1.5 fell;
   `y_cpc_RU` 0.8 → 1.7 rose. Also `g_cpc_EN` 2.2 → 5.2.

4. **The 6 anomaly low-lead days do not point to Russia.** 9 weekdays ≤7 form leads Mar–Nov: 3 are
   Google Ads-off days (23 Sep, 26–27 Oct = 5 each), 6 are genuine anomalies. On those 6, Russian is
   18 of 39 leads = **46%** vs ~44% on normal weekdays — Russian and English fall together. No
   Russia over-representation.

5. **Friday is light only outside the strong period.** Mar–mid-Aug Friday mean 11.7 vs Mon 13.4 /
   Tue 14.2 / Wed 14.6 / Thu 14.3; **9 of the 21 weekdays under 10 leads are Fridays** (43% vs 20%
   expected). In the Aug–Oct strong period Friday is normal (17.9 ≈ Thursday). The earlier blanket
   "Friday is a normal day" was an over-correction.

6. **Form: server accepts every *sent* submission, but that does not settle the typed-and-left question.**
   68 of 68 `POST /wp-json/ws-form/v1/submit` = HTTP 200 (62 submissions over 12–14 Nov). But a server
   log proves nothing about the **43 of 92 visitors who typed and did not send** (Clarity, 11–14 Nov).
   That is still OPEN — requires reviewing the Clarity recordings.

7. **Bot filter corrected:** the "headless" label was an undocumented inference; no user-agent in the
   file contains "headless". The actual rule is **desktop Linux x86_64 Chrome + no GA client ID**.
   Bots inflated the p90 (US desktop 8.18 s → 7.50 s), NOT the never-finished rate: US is **0.5%
   (1 of 210) without any filter**.

8. **`network_estimate` caveat:** desktop reports "4g" for ~91% of views — a browser default, not a
   real signal. Only mobile's 76% "4g" is meaningful.

## Standing recommendation (unchanged in scope)

The Russia CDN/byte-cap throttle is a real defect and worth fixing (serve Russia outside Cloudflare),
but it is **not the driver of the low-lead days or the trend**. The remaining open item is the
43/92 typed-and-left form abandonment, pending Clarity recording review.
