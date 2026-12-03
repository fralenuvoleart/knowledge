---
id: "8c52265c-76fa-4175-b0bd-a5a4867f72c0"
title: "pbservices.ge lead investigation reconciliation (Nov 2026) — form healthy, Aug–Oct advertising spike, Russia throttle, bot traffic"
description: "Final reconciled conclusion of the 14 Nov 2026 lead-investigation: the webform is healthy, the Aug–Oct lead spike was advertising spend not a fault, Russia is the one segment below baseline (CDN throttle), and the weekday low-lead days have specific traffic-side causes."
status: "active"
created_at: "2026-11-15T07:05:33.254Z"
updated_at: "2026-11-15T07:05:33.254Z"
content_hash: "01bc8e3ea350c68b1fb730da190c286e3153afb9e84ff35d31ed73345d4df11a"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/analysis-2026-11-14"
session_ids:
  - "a5454c90-ea38-46bd-9b43-4b55cee07fd7"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — reconciled conclusion (14–15 Nov 2026)

Final answer from the analysis-2026-11-14 lead investigation. It reconciles two competing reports
(Claude, business-side; DSH, technical-side) against live data pulled from GA4, the WordPress DB over
SSH, the server access/error logs, and the fralenuvole beacon. Working folder:
`~/code/knowledge/projects/pbservices/lead-investigation/analysis-2026-11-14/`.

Depends on and does not repeat: the beacon RUM schema/findings (`0c610373-6850-42b8-a197-f3d43f2bccfc`,
owns the Russia byte-cap/68%-incomplete measurement) and the "no leads" complaint investigation
(`7bf80f55-85c4-4e06-a892-4c584426a34b`, owns the form-submission end-to-end proof).

## Verdict up front
The website is healthy; the webform is not broken and does not need fixing. The only genuinely
below-normal segment is Russia, and that is a network/CDN throttle, not site code.

## Ground truth checks
- Form submits: 68 of 68 POSTs = HTTP 200 OK. Zero failed submits.
- PHP error log clean (only bot `wp-admin/` probes and one slow wp-admin update).
- WS Form DB: ~20 submissions/day over the last 7 days (purged before 8 Nov, so history lives in
  Monday/GA4).
- GA4 `FRL_submit_conversions` ≈ 14/day, matching Monday webform leads.
- Webform leads weekday average: BASE 13.6 → HIGH 19.5 → NOW 14.4 (back to normal).

## The four answers
1. **Why some weekdays are low-lead?** Not random, not the site. 9 low weekdays (≤7 form leads) over
   Mar–Nov; 7 of 9 explained: 4 were Fridays (Friday mean 12.6 vs Tue 14.5 / Thu 14.8 — the lightest
   day), 3 were Google Ads-off days (23 Sep, 26–27 Oct), 2 true outliers (9 Jun, 10 Aug). Traffic-side.
2. **Why leads decreased lately?** The webform did not break. Aug 17–Oct 23 was an unusually high
   period (~110–120/week) pushed by extra Google Ads spend (+21%) and the Yandex pay-per-enquiry
   campaign (449). When spend eased, leads returned to normal (~86/week). Not a fault.
3. **Why do users see errors?** No real server errors. The "errors" are: Russia — ~59% of Russian
   visitors never complete the load (on 4G, connection cut at ~16 KB = Russian ISPs throttling
   Cloudflare CDN); "slow Western desktop" = bots (2 of 191 US desktop views had a GA client id;
   AWS/Google Cloud/DigitalOcean IPs; Linux Chrome); script errors near-zero (17 total, mostly
   Turkey/Georgia). Real Georgia visitors load ~96% of pages in ~1s.
4. **What to fix?** Two real problems, in value order: (a) the Russia throttle — the one thing losing
   leads (Russian leads now 5.0/day vs 5.9 base); fix is infrastructure, not code: route RU visitors
   through a non-Cloudflare CDN or a Russia-local edge/hosting. (b) Bot traffic polluting lead
   analytics — filter it in GA4. The form needs no fix; only optional UX polish (deferred-JS menu/form
   delay, blank header gap).

## Report split (which is better for what)
- **Claude (business):** right for Q1/Q2 (lead data, correct periodization, form not broken). Weakness:
  buried Russia lead-loss as "constant" instead of flagging it as the one segment below baseline.
- **DSH (technical):** right for Q3/Q4 (cleaner measurement, found the Russia byte-cap and bots).
  Weakness: ranked form drop-off #1, which the server data disproves (68/68 OK).
- Only clash (the form) is settled in Claude's favour. Use Claude's periodization for *why leads moved*
  plus DSH's Russia/bot findings for *what is technically wrong*.
