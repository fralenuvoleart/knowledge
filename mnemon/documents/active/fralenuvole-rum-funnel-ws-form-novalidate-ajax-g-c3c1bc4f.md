---
id: "c3c1bc4f-b09e-4ff8-8763-4c4ff8ae74c3"
title: "Fralenuvole RUM funnel — WS Form novalidate/AJAX gap and the deferred submit-verdict design (pre-deploy)"
description: ""
status: "active"
created_at: "2026-11-17T01:49:16.381Z"
updated_at: "2026-11-17T01:49:16.381Z"
content_hash: "ea1c4476288b5dab15e64e1b13f00bb6a1dd8b353bae3eb715f65b187aff93fa"
source_paths:
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum.php"
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum-receiver.php"
  - "automations/.agents/skills/kinsta-logs/scripts/rum.py"
session_ids:
  - "957a6346-a472-410b-ae0a-cc0120e61929"
memory_body_ids:
  []
---

Follow-up to the funnel design record `da6f348f-c5b7-4512-b138-ba840da97b1f` (form events, `input[type=email]` criterion, accounting nuances). This records a correctness gap found at the end of that review, plus the specified fix that was agreed to land **before** the form events go live.

## The gap: `submit_ok` is a guess and `submit_blocked` can never fire for WS Form
Evidence from the live plugin (WS Form Pro):
- WS Form renders forms with `novalidate` (`ws-form-pro/shared/js/ws-form.js:372`), so the browser never runs native constraint validation → no `invalid` event → `submit_blocked` can never fire for the site's only forms.
- WS Form validates and POSTs by AJAX *after* the submit event (`public/js/ws-form-public.js:2211-2213`, `:3585`), so a rejected email, a failed phone rule, or a server-side spam block all surface as `submit_ok`.

Net effect: the funnel would print a clean `form_start → attempt → ok` chain for exactly the visitors whose submissions failed — the opposite of the conclusion the funnel exists to draw.

## Decision
Fix before deploying the form events. The form events are new and not live yet, so there is no misleading data to flush; deploying first would collect a wrong funnel for as long as the fix takes.

## Proposed design (deferred verdict)
- On submit, a form **without** `novalidate` reports `submit_ok` immediately (browser validation is authoritative).
- A form **with** `novalidate` (WS Form) defers ~900 ms, then probes `form.querySelector(':invalid')` and `.wsf-invalid`, emitting exactly one verdict.
- Add a `pagehide` flush so a navigation before the settle window still emits the verdict.

Cost: ~400 bytes, one 900 ms settle window, one pagehide flush. Risk is low and strictly additive: the worst case (WS Form rejects slower than the settle window) falls back to today's behaviour, so it can only add correct verdicts. It references WS Form only via two CSS selectors that match nothing on any other form. Treat it as its own change with its own gate/test (deferred-verdict mechanism), not a string change riding an already-verified build.

## Files
- `wp-content/plugins/fralenuvole/core/debugger/rum/rum.php` (inline beacon printer)
- `wp-content/plugins/fralenuvole/core/debugger/rum/rum-receiver.php` (receiver; allowlist must gain any renamed event)
- `automations/.agents/skills/kinsta-logs/scripts/rum.py` (reader; derived "real failures" metric lives here)
