---
id: "57618981-7313-4682-a0b5-4025bc6743a1"
title: "pbservices.ge lead investigation — 16 Nov layer: no-JS form fix dropped, Claude gaps absorbed, fresh Kinsta/Clarity confirmation"
description: ""
status: "active"
created_at: "2026-11-16T02:32:46.667Z"
updated_at: "2026-11-16T02:32:46.667Z"
content_hash: "12a04d268e01288b681e3079ea380355fc5fbbb627cb369c9e57a44001f852b7"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md"
  - "~/code/knowledge/projects/pbservices/lead-investigation/low-leads-anlysis.md"
  - "~/code/knowledge/projects/pbservices/lead-investigation"
session_ids:
  - "4de1364a-8203-4aaa-a92e-5f30fe297383"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — 16 Nov 2026 layer

Refines `e93e212e-f012-42b3-be87-033117e0e85f` (15 Nov "final layer"). Three things happened
after that record: the owner rejected the "form must work without JavaScript" fix as unrealistic, the
report absorbed four items that were missing versus Claude's parallel investigation, and fresh
Kinsta + Clarity data (15–16 Nov) confirmed the report with one update.

Artifacts:
- `~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md` — main report (webform-scoped)
- `~/code/knowledge/projects/pbservices/lead-investigation/low-leads-anlysis.md` — analysis report (note filename typo "anlysis")

## 1. Corrected systemic fix list

The owner rejected "the form must work without JavaScript" (a full no-JS rewrite is not viable).
Section 3 was rewritten around achievable fixes that keep the failure from happening:
1. **Send the conversion signal from the server** (small PHP change), not page scripts — also repairs Yandex 118620449 tracking.
2. **Load form/menu scripts early + fix the WS Form defer bug.**
3. **Cut page weight** (722 KB critical path).
4. **Serve Russia's scripts outside Cloudflare.**

Logs and form events are only **verification**, not the solution. The header now frames the problem as
"built and counted by JavaScript that can stall", and the fix is to make that JS load early and move the
signal server-side.

## 2. Four gaps absorbed (was not comprehensive vs Claude)

| Item | Detail |
|---|---|
| Monday board vs webform split | board 31.7 → 21.6 all items (−32%) overstates the webform loss because hand-entered WhatsApp/Telegram contacts (4.7/weekday) stopped 23 Oct; webform itself fell only 19.5 → 14.4 |
| Judge weeks, not days | normal week = 69–114 webform leads (avg 86) |
| Google Ads budget loss | 11–23% of impressions lost to budget — part of fewer clicks is budget, not demand |
| Cloudflare "Challenge bots" | VPN/data-centre visitors get challenge pages — unmeasured possibility, cannot confirm or rule out |
| 15 Nov production change | Autoptimize "Also defer inline JS" turned OFF — likely already fixes the WS Form bug; re-measure to confirm |

Still excluded by scope: WhatsApp/Telegram untracked stop (23 Oct) — webform-only scope.

## 3. Fresh 15–16 Nov Kinsta + Clarity data — report confirmed, one update

Files saved to `~/code/knowledge/projects/pbservices/lead-investigation/`:
- `beacon-2026-11-15.tsv` (full day, 594 KB), `beacon-2026-11-16.tsv`
- `access-2026-11-15-16.log` (4.4 MB)
- `clarity-data/2026-11-16T0229Z_days3_Country-Source-URL.json` (13–15 Nov)

Confirmed vs report:
- Russia never-finish: **56%** (42 of 75) on 15 Nov — still the dominant problem.
- Server healthy: **18/18** WS Form submissions = 200 OK; error log only bot scans.
- Script errors: **5.0%** of views (43 of 857); WS Form/jQuery only ~0.6% (5 jQuery + 1 ws_form_settings events).

Updated — the WS Form fix appears to have worked: the 5 "jQuery is not defined" errors were one Russian
view at 07:53 UTC on 15 Nov, *before* the ~14:00 UTC inline `ws_form_settings` change; **no jQuery errors
after 07:53** through 16 Nov 02:27. Recommend a full re-measure day to confirm.

Refined — script errors are not Russia-concentrated: Clarity 13–15 Nov shows Russia only **4 of 58**
script errors; Georgia 17, Turkey 15, Kazakhstan 10. Errors are third-party (Yandex in-app
fireChangeEvent/notifyReadyEvent = 62 events; GreenShift xbrowser/swiper = 9), not the form and not
Russia geography.

No new evidence on the "conversion collapse" low days: 15 Nov was a normal day (18 submissions), so those
stay unexplained until a low day falls inside the logging window.

## Open item (pending owner approval at end of checkpoint)

Three suggested edits to `low-leads-anlysis.md` were offered but not yet applied: mark the jQuery "still
open" question as resolved (pre-fix event), add the 15–16 Nov confirmation (5.0% / 62 of 125 events
Yandex in-app), and add 15 Nov's Russia 56% figure alongside the 12–14 Nov 60%.
