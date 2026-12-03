---
id: "fd04af85-be9e-47ce-9996-523367b29de2"
title: "pbservices.ge edge cache keys on gclid — measured header evidence, tracking-safety proof, and the Kinsta cache-rule request"
description: "Live investigation (12 Nov 2026) of Kinsta edge cache keying on Google click IDs for pbservices.ge: per-parameter cf-cache-status / x-kinsta-cache results, TTFB cost of a unique gclid, proof that tracking is browser-side (byte-identical HTML), the four-parameter exclusion request, and the gbraid/wbraid/gad_source capture gap in the channel-tracking module."
status: "active"
created_at: "2026-11-12T08:51:21.873Z"
updated_at: "2026-11-12T08:51:21.873Z"
content_hash: "a5d8e8b77655adc76d85b5666314e00406b62fc0af7ea76098e0d07808c05747"
source_paths:
  - "wp-content/plugins/fralenuvole/public/channel-tracking.php"
  - "wp-content/plugins/fralenuvole/assets/js/public-channel-tracking.js"
session_ids:
  - "b54da2b3-41e6-4993-a11e-0d5516e1fa35"
memory_body_ids:
  []
---

# pbservices.ge — edge cache keys on `gclid` (12 Nov 2026)

Question answered: *"If I ask Kinsta to ignore `gclid`/`utm_*` in the edge cache, will I lose ad
attribution?"* Answer: **request it; tracking is browser-side and unaffected.**

Same site and cache layer as [the WS Form 401 records](6a0f7f25-3700-412b-82f7-b2bf589ec101) — note that
document refutes the "stale nonce from cached HTML" reading, which is why a cache-key change here was
argued safe rather than assumed safe.

## Measured cache behaviour (live, `pbservices.ge`)

Repeated GETs with unique parameter values, reading `cf-cache-status`, `ki-cf-cache-status`,
`x-kinsta-cache`:

| Query | First hit | Second hit | Reading |
|---|---|---|---|
| `?gclid=…` | edge `DYNAMIC`, `ki-cf-cache-status: SAVING`, origin `HIT` | `HIT`, `age: 1` | edge MISS, then stored — one object per click value |
| `?gbraid=…`, `?wbraid=…`, `?gad_source=…` | same | same | same miss-then-store |
| `?utm_source\|medium\|campaign\|term=…` | edge `HIT`, `age: ~19 000` | `HIT` | already excluded from the edge key |
| `?fbclid=`, `?yclid=` | origin/edge `HIT` | — | already excluded |
| `?msclkid=` | origin `BYPASS` | — | not in the origin page-cache allow-list |
| `?foo=bar`, `?zzz=1` | edge `DYNAMIC`, origin `BYPASS` | — | bypasses everything, not cached |

So the edge key currently excludes `utm_*`, `fbclid`, `yclid` but **includes** the four Google Ads
parameters. The server-side Kinsta page cache already ignores all of them, including `gclid` — visible
as `x-kinsta-cache: HIT` with a fresh click ID.

## Cost of the miss

3 runs each, same page:

```
clean URL (edge HIT)      ttfb 0.19–0.27 s   total 0.64–1.49 s
unique gclid (edge MISS)  ttfb 0.59–1.04 s   total 1.08–2.40 s
```

Plus cache pollution: the home page HTML is 720 314 bytes, and two clean fetches are byte-identical
(`md5 5e0f8345…`), so every ad click stores a near-duplicate 720 KB object in each PoP.

## Why attribution survives

- GA4 and Google Ads read `gclid` in the browser from the address bar; a cache decision never rewrites
  `window.location`.
- Plainest proof: `/contact/` fetched with `?gclid=…&utm_source=…&utm_medium=…&utm_campaign=…` is
  byte-identical to the clean page (`md5 372039baa262cd595dc34f12b3ea5aab`). The channel-tracking script
  and the `channel_source` / `channel_medium` hidden fields are inside that same HTML, filled at runtime.
- Code path: the plugin only enqueues the script and passes config
  (`wp-content/plugins/fralenuvole/public/channel-tracking.php`); the JS reads
  `window.location.search` at runtime, writes `_channel_*` cookies for 90 days, then fills fields by
  `[name]`, `[name$="[channel_x]"]` and `[data-name]`
  (`assets/js/public-channel-tracking.js`). WS Form's own tracking is also `client_source`.
- A grep of every PHP file in `plugins/`, `themes/`, `mu-plugins/` for `$_GET['gclid'|'utm_*'|'gbraid'|'wbraid']`
  found no page-rendering read; the `$_GET` uses are admin, preview and WS Form's REST submit.

## The request to send (to Kinsta support)

Exclude exactly `gclid`, `gbraid`, `wbraid`, `gad_source` from the **edge cache key** for
pbservices.ge — from the key only, not stripped from the request. Explicitly not a blanket "ignore all
query strings" rule (that would collapse pagination, search and preview URLs). Ask for confirmation that
the rule covers HTML pages, not just static assets. Mechanism is a Cloudflare cache rule behind Kinsta's
edge ([Kinsta Edge Caching](https://kinsta.com/docs/wordpress-hosting/caching/edge-caching/),
[Cloudflare Cache Rules settings](https://developers.cloudflare.com/cache/how-to/cache-rules/settings/)),
so it is a support ticket, not a dashboard toggle.

## Side finding — capture gap in the tracking module

The JS captures only `utm_*`, `gclid`, `fbclid`. It never reads `gbraid`, `wbraid` or `gad_source`, so an
iOS Google Ads click arriving without `gclid` falls back to the referrer and lands as `google / organic`.
Pre-existing, independent of caching; worth a separate small change.

## Caveat

The `age` values on `utm_*` hits (~19 000 s) show those objects were already cached before the test, i.e.
the exclusion is pre-existing Kinsta behaviour, not something this session configured. No site or Kinsta
setting was changed during the investigation.
