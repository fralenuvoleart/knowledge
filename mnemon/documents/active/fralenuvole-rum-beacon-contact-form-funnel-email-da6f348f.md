---
id: "da6f348f-c5b7-4512-b138-ba840da97b1f"
title: "Fralenuvole RUM beacon contact-form funnel — email criterion and accounting nuances (Nov 2026)"
description: ""
status: "active"
created_at: "2026-11-17T01:39:20.686Z"
updated_at: "2026-11-17T01:39:20.686Z"
content_hash: "f49fbe9736e47af983b64a10f28b1eb732e783361f784da3fc8b0e462ae3c341"
source_paths:
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum.php"
session_ids:
  - "60153b4f-d77c-4171-8640-604f5228238f"
memory_body_ids:
  []
---

# Fralenuvole RUM beacon — contact-form funnel design

Follow-up to the Phase 2 record `24d9e63d-3a99-46de-98de-c640c6602d17` (same `core/debugger/rum/` pair) and the schema/findings record `0c610373-6850-42b8-a197-f3d43f2bccfc`. This records the contact-form funnel added to `rum.php` after Phase 2, its final selection criterion, and the accounting nuances discovered while reviewing it.

Files: `wp-content/plugins/fralenuvole/core/debugger/rum/rum.php` (inline beacon printer), `rum-receiver.php`, and the reader `automations/.agents/skills/kinsta-logs/scripts/rum.py`.

## Funnel events
`form_start`, `submit_click`, `submit_ok`, `submit_blocked` — all gated on one rule. Derived metric: "real failures" = `submit_click − submit_ok − submit_blocked`, computed in the reader; the old 300 ms failure timer was removed entirely.

## Selection criterion (final)
A "lead form" is any `<form>` containing `input[type=email]`. This is plugin-agnostic and replaced two earlier attempts:
1. Gating on the WS Form class `form.wsf-form` — tied to the plugin, broke on plugin swap.
2. "Any non-search `<form>`" — negative rule, would swallow future newsletter/login forms.

Why email won: it is a positive criterion (says what a lead form *is*), and email is the true common denominator (a lead needs a reply address). Caveat: a newsletter form also has email, so if one is added the rule becomes "email plus one more field".

## Fixes (false triggers in live HTML)
The popup close (`button.gspb_slidingPanel-close`), nav submenu toggles (`button.wp-block-navigation__submenu-icon`), CTA modal (`button.gspc-btn-primary cta-modal`), and the search box (`input[type=search]` outside any form) all falsely fired the funnel. Fixed by gating every event on the lead-form rule, capping `submit_blocked` at 5 per view (like `js_error`) and tying it to a real submit attempt (`sc=1`), and removing the timer.

## Marker-gap / performance tweaks (user's edit, reviewed OK)
- `lead(f)` is memoized on the form and re-checks a non-lead form only when `f.elements.length` changes (live collection) — catches WS Form rendering its email field *after* the listener attaches.
- `pf(t)` returns `t.form || t.closest("form") || 0` — `t.form` fast path with closest fallback for non-form-control targets.
- `keydown` Enter handler (excludes `TEXTAREA`) captures Enter-to-submit, which fires no click event.

## Known accounting nuances (not bugs)
1. Enter-to-submit sets `sc=1` but emits no `submit_click`, so `submit_ok`/`submit_blocked` can exceed `submit_click`. "Clicked submit" is therefore narrower than "submit attempts"; if the funnel should read as attempts, emit `submit_click` (or rename to `submit_attempt`) from the keydown handler too.
2. Enter in a `<select>` sets a spurious `sc=1` (cleared after 1 s) — harmless.
