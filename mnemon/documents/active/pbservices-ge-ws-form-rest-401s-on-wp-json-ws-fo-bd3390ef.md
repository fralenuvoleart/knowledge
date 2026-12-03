---
id: "bd3390ef-6bc1-4e00-b683-8469843632a4"
title: "pbservices.ge — WS Form REST 401s on /wp-json/ws-form/v1/form/12/full/ traced to the 7 Nov 2026 edge-cache TTL change (open investigation)"
description: "Live Kinsta log investigation (09 Nov 2026) of persistent 401s on the WS Form \"full form\" REST route: request timeline, the only 200s ever seen (29 Sep, wp-admin nonce), correlation with the 07 Nov 16:30 edge-cache TTL change to 7 days and Bot protection \"Challenge bots\", nonce-in-cache hypothesis, and three remediation options awaiting owner approval."
status: "active"
created_at: "2026-11-09T11:44:42.643Z"
updated_at: "2026-11-09T11:44:42.643Z"
content_hash: "786033126c105f2ea0f99550da83b7b63476a9edc5d7b7ac02d576e2da75a63c"
source_paths:
  []
session_ids:
  - "685f9f26-15d8-4aac-9e32-68291c38eeb3"
memory_body_ids:
  []
---

# WS Form REST 401s on pbservices.ge (open, 09 Nov 2026)

Status: **diagnosed, not fixed** — owner approval required before any change. Investigation run live
against Kinsta site `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2` (`pbservicesge`), Live environment,
plus the 118 older on-disk run folders (Jul → 09 Nov 2026).

## Finding

Exactly one endpoint fails, and it never recovers:

| Route | Calls (06 Nov 20:02 → 09 Nov 11:40 UTC) | Result |
|---|---|---|
| `GET /wp-json/ws-form/v1/form/12/full/` | 38 | **38 × 401**, no 200 |
| `GET /wp-json/ws-form/v1/config` | 31 | 31 × 200 |

The lightweight config loads; the full-form call is refused. Last 401 at **09 Nov 10:38:20 UTC**, ~1 h
before the log fetch — i.e. it was still happening at investigation time.

| Day (UTC) | 401s on `form/12/full` |
|---|---|
| 7 Nov | 35 (from 16:43, bursty until ~22:00) |
| 8 Nov | 0 |
| 9 Nov | 3 (09:21 ×2, 10:38) |

Not new: the same route failed occasionally all summer — 2 hits 20 Jul, 2 on 30 Jul, 4 on 6 Sep, always
401 (confirmed by re-scanning every historical run folder; all other runs: 0). What changed on
**07 Nov 16:43** is volume and totality.

The only 200s this route has *ever* returned are five calls on **29 Sep, 19:02–19:03 UTC**, all referred
from `wp-admin` (`admin.php?page=wpcode-snippet-manager`). Interpretation: the route answers a logged-in
admin with a valid nonce and refuses an anonymous page load.

## Correlation (hypothesis, not proven)

Kinsta activity log for the site, 13 minutes before the first 401:

```
07 Nov 16:30  updateCacheExpiration     Cache expiration set to "7 days" on environment: Live
07 Nov 02:10  updateBotProtectionLevel  Bot protection level → "Challenge bots"
07 Nov 16:43  first 401 on /form/12/full/
```

Read: `/form/12/full/` is nonce-protected. A page cached at the edge for up to 7 days carries an HTML
nonce that no longer matches the visitor, so the page's script asks REST for the form and is refused.
The burst on the first evening is pages cached with older nonces; on 8 Nov the cache had settled; the
3 hits on 9 Nov are visitors arriving on uncached or re-cached pages.

Cannot be proven from logs alone: Kinsta does not record WordPress plugin updates, so a WS Form change
on 7 Nov is not excluded. The 16:30 → 16:43 gap is the strongest available correlation.

## Visitor shape (39.49.160.60, 9 Nov 09:20–09:22 UTC)

```
09:20:38 200 /
09:20:39 200 /contact/
09:20:39 200 /ru/kontakty/
09:20:39 200 /services/bank-account-georgia/
09:21:07 401 /wp-json/ws-form/v1/form/12/full/
09:21:14 401 /wp-json/ws-form/v1/form/12/full/
```

Normal page loads, then the form call refused. 7 Nov hits have the same shape — referers are real
service/blog pages in en/ru/ar, user agents are real browsers with a few AdsBot.

Separate matter: a scripted `curl` of a live page returns **403 with a `__cf_bm` cookie** (Cloudflare
bot challenge) — the 07 Nov 02:10 bot-protection setting. Scripted page checks are therefore not
possible against the live site; a real browser gets through. Do not read that 403 as the 401 bug.

## Remediation options (awaiting approval, nothing changed)

1. **Preferred — fix the cause, not the cache.** On a freshly loaded page in DevTools, check whether the
   WS Form config is inlined in the HTML. If it is missing, the form's own loading path is the bug and
   the REST call should not be needed at all.
2. **Hosting lever.** Shorten the edge TTL, or exclude form pages from edge cache, so a stale nonce is
   never served. The setting to change is the 7-day expiry set 07 Nov 16:30.
3. **Reporting lever.** The `form-config-rest` signal already fires ("Form config fetched over REST
   after the page loaded", 44 this window) but is not mapped to a tracked finding, so it stays a
   candidate. Mapping it would make every run report it with history.

## Related documents

- `de296628-165e-437c-b98a-3fe5ac724a63` — findings register; row 18 already lists WS Form REST 401s.
- `82f1989d-fb9f-422a-8e17-de36df00df68` — owner-confirmed site facts (7-day edge TTL, admin IP).
- `9cfa290b-4918-4399-8553-fc702f3b460f` — origin of the WS Form fallback signal in the merge.
