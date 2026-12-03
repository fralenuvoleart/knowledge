---
id: "6a0f7f25-3700-412b-82f7-b2bf589ec101"
title: "WS Form REST 401s on pbservices.ge — root cause confirmed (deferred footer config) and the earlier edge-cache/nonce theory refuted"
description: "Resolution record for the 09 Nov 2026 WS Form 401 investigation: the 7-day edge TTL / stale-nonce hypothesis is refuted by referer and IP data; the real cause is Autoptimize deferring the externalized footer config so WS Form falls back to REST /ws-form/v1/form/<id>/full, and the exclusion in external-footer-wsform.php is what stopped the visitor-facing failures."
status: "active"
created_at: "2026-11-09T11:53:17.277Z"
updated_at: "2026-11-09T11:53:17.277Z"
content_hash: "e9e7d3202ea6cd843a35014783cc5f2960b03cce1f24a996209e746f0d85487b"
source_paths:
  []
session_ids:
  - "3995b12b-73ff-4369-82ae-3280d63824e0"
memory_body_ids:
  []
---

# WS Form REST 401s on pbservices.ge — resolution (09 Nov 2026)

Follow-up to [the open investigation](bd3390ef-6bc1-4e00-b683-8469843632a4). That document records the
evidence up to 09 Nov 11:40 UTC and proposes three remediations on the assumption that the 7-day edge TTL
(07 Nov 16:30) was feeding stale HTML nonces into the page. **That hypothesis is refuted. This document
holds the corrected diagnosis and the code-level cause.**

Status: cause identified, fix already present in the plugin; no site change was made during the
investigation. Remaining loose end is the `page=fralenuvole` admin preview, which is cosmetic.

## The refutation

The 38 logged 401s on `GET /wp-json/ws-form/v1/form/12/full/` (06–09 Nov window) were split by referer:

| Day (UTC) | From public pages | From `wp-admin` | Distinct IPs |
|---|---|---|---|
| 7 Nov | 35 | 0 | 22 |
| 8 Nov | 0 | 0 | – |
| 9 Nov | 0 | 3 | 1 |

- Last 401 referred from a **public** page: **07 Nov 22:22:32 UTC**
  (`https://pbservices.ge/ru/uslugi/razreshenie-rabotu-gruzii/`).
- Last 401 at all: **09 Nov 10:38:20 UTC**, referer
  `https://pbservices.ge/wp-admin/admin.php?page=fralenuvole`, single IP `39.49.160.60`, one browser
  (`Mozilla/5.0 (Windows NT 10.0; Win64; x64)`), three hits (09:21:07, 09:21:14, 10:38:20) — almost
  certainly the owner testing the screen.
- After 10:38:20, **273 requests from 134 distinct IPs over 72 minutes with zero ws-form 401s**.

`wp-admin` is never served from the Kinsta edge cache, so a three-hit cluster there cannot be stale-nonce
in a cached page. That removes the only mechanism the cache-TTL reading had. The visitor-facing failure
ended on 07 Nov, ~around the time the footer-config problem was dealt with — not when the cache settled.

## Actual cause (code-level)

WS Form ships its form JSON inline in the footer (`window.wsf_form_json[12]`). The plugin
(`fralenuvole` repo, `modules/wsform/`) externalizes that ~150 KB block into a content-hashed static file
to keep it out of the HTML and let the browser and edge cache it — option `wsform_external_footer`
(default `1`, "Externalize Footer Config"), registered in
`modules/wsform/config-options-wsform.php` and required from `modules/wsform/wsform.php:25`.

Failure mode, as written in the header of `modules/wsform/external-footer-wsform.php`:

> Deferred, it ran after WS Form's deferred scripts, so WS Form found no config and fell back to REST
> (`/ws-form/v1/form/<id>/full → 401`). Not deferred, it runs during parsing like the original inline
> script, before WS Form's deferred scripts.

Autoptimize was deferring the external file. The fix in the same file is the
`autoptimize_filter_js_dontmove` filter (`frl_wsf_autoptimize_exclude_defer()`), which adds the footer
file's basename to Autoptimize's don't-move pattern so it keeps its parsing-time execution order.

Corroboration: the HTML pasted from the live site carries `window.wsf_form_json[12]` **inline**, i.e. the
healthy state where the page never asks REST for the form.

## What to remember when reading these logs

- `GET /wp-json/ws-form/v1/config` answering **200** while `/form/<id>/full/` answers **401** is the
  signature of a *missing inline config*, not of a cache/nonce problem. The two routes are not
  interchangeable evidence.
- The only 200s `/form/<id>/full/` ever returned (29 Sep, 19:02–19:03 UTC, five calls) came from
  `wp-admin/admin.php?page=wpcode-snippet-manager` — an authenticated admin with a valid nonce. An
  anonymous front-end load is expected to 401 *if* the route is reached at all, so presence of the call
  is itself the anomaly.
- The `form-config-rest` signal in the `kinsta-logs` skill (`.agents/skills/kinsta-logs/scripts/`) fires
  on exactly this fallback; it is still only a candidate, not mapped to a tracked finding in the
  findings register. Mapping it would make this class of regression visible on every run with history.

## Open items

1. `page=fralenuvole` admin screen still calls the route and will always 401 there — that screen never
   gets the frontend footer config. Harmless unless the preview is meant to work.
2. `wsform_external_footer` could not be read on live: the Kinsta WP-CLI call returned
   `environment not found` for the live env id, so the option value was inferred from the HTML, not read.
3. Bot protection "Challenge bots" (set 07 Nov 02:10) is a separate matter: a workstation `curl` of
   `/services/company-registration-georgia/` returns **403 with a `__cf_bm` cookie**, so scripted
   page checks from here are not possible; a browser gets through.
