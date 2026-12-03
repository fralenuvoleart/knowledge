---
id: "d9ae0272-c87c-42ca-b1a4-dc21a6800cb9"
title: "Fralenuvole RUM form funnel — as-built after submit_attempt rename and deferred verdict (Nov 2026)"
description: "As-built state of the RUM form funnel after the submit_attempt rename and the WS Form deferred-verdict implementation, including skill-side reader updates and the verdict-latency conclusion."
status: "active"
created_at: "2026-11-17T02:10:03.042Z"
updated_at: "2026-11-17T02:10:03.042Z"
content_hash: "41664a562471a81f43d475359bac85779408b922f2fa8c24e3e95d0f83fe2a50"
source_paths:
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum.php"
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum-receiver.php"
  - "automations/.agents/skills/kinsta-logs/scripts/rum.py"
  - "automations/.agents/skills/kinsta-logs/scripts/perf_exec.py"
session_ids:
  - "767a4400-f59e-48b1-b04a-66303e1ed57a"
memory_body_ids:
  []
---

As-built follow-up to the funnel design records `da6f348f-c5b7-4512-b138-ba840da97b1f` (email criterion, pre-rename events, accounting nuances) and `c3c1bc4f-b09e-4ff8-8763-4c4ff8ae74c3` (pre-deploy deferred-verdict design). Those two records describe the design and plan; this one records what actually shipped and where the implementation diverges from the plan.

## Event rename landed
`submit_click` is now `submit_attempt`, emitted from both the click handler and the keydown Enter handler, each guarded by `if(sc)` so a click + Enter on the same attempt is not double-counted. The receiver allowlist in `rum-receiver.php` already contains `submit_attempt` (verified). The funnel stages now nest: `form_start → submit_attempt → submit_ok | submit_blocked`.

## Keydown Enter gate (final)
Positive test, not an exclusion list: the handler proceeds only for `INPUT` elements whose `type` is a single-line text input — excluding `checkbox|radio|submit|button|file|image|reset|range|color|hidden`. This also excludes `SELECT`, `TEXTAREA`, and `A` in one condition. Enter on a focused submit button is unaffected (it fires a real click, and the click path already sets `sc`). `pf(t)` uses `t.form` fast path with `closest("form")` fallback.

## Deferred verdict implemented
- A form **without** `novalidate` reports `submit_ok` immediately (browser validation authoritative); the native `invalid` handler still covers these forms, gated on `sc` and capped at 5.
- A form **with** `novalidate` (WS Form) defers, probes `form.querySelector(":invalid")` and `.wsf-invalid`, settles at 900 ms then re-probes at 1600 ms, and flushes on `pagehide`.
- **Divergence from plan:** the actual settle is ~2.5 s (900 + 1600 ms), not the ~900 ms the plan specified.
- The WS Form-specific selectors `.wsf-invalid`, `.wsf-field-wrapper`, `.wsf-invalid-feedback` match nothing on any other form (safe fallback).

## Skill-side updates (applied, gate green)
- `rum.py`: reader now consumes `submit_attempt`; metric renamed `clicked` → `attempted`. Funnel fields: `started`, `attempted`, `submitted`, `blocked`, `failed`, with `failed = max(0, attempted - submitted - blocked)`.
- `perf_exec.py`: prose reads "tried to submit"; empty-guard checks `started`/`attempted`.
- Tests pass (`test_signals.py`, window filter, refuses-percent-of-pages).

## Caveats (not bugs)
- A rapid double-submit inside 900 ms loses the first verdict.
- Verdict latency `t(submit_blocked) − t(submit_attempt)` is **not** the visitor's real wait: the verdict fires only at the fixed probes (~900/1600 ms) or pagehide, so the difference is a step function, not an AJAX latency distribution. For a real form-response-time metric, record it from WS Form's own completion event rather than from the probe.

## Files
- `wp-content/plugins/fralenuvole/core/debugger/rum/rum.php` (inline beacon printer)
- `wp-content/plugins/fralenuvole/core/debugger/rum/rum-receiver.php` (receiver allowlist + columns)
- `automations/.agents/skills/kinsta-logs/scripts/rum.py` (reader/funnel aggregation)
- `automations/.agents/skills/kinsta-logs/scripts/perf_exec.py` (report prose)
