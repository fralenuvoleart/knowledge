---
id: "4f44e3d9-ba14-43d2-af4b-4e890514c396"
title: "Fralenuvole RUM form funnel — submit_unresolved event and the unresolved bucket (Nov 2026)"
description: ""
status: "active"
created_at: "2026-11-17T22:40:08.813Z"
updated_at: "2026-11-17T22:40:08.813Z"
content_hash: "4c7b7fd7ba8f339bf7dcbbd830c52d02c0fec0c60917bdf9991626b8300729a2"
source_paths:
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum.php"
  - "wp-content/plugins/fralenuvole/core/debugger/rum/rum-receiver.php"
  - "automations/.agents/skills/kinsta-logs/scripts/rum.py"
  - "automations/.agents/skills/kinsta-logs/SKILL.md"
session_ids:
  - "37709878-c55f-4f8a-b018-159dfba2f456"
memory_body_ids:
  []
---

Follow-up to the deferred-verdict as-built (doc `d9ae0272-c87c-42ca-b1a4-dc21a6800cb9`) and pre-deploy design (doc `c3c1bc4f-b09e-4ff8-8763-4c4ff8ae74c3`). Records the `submit_unresolved` signal added to the beacon and its reader-side accounting.

## Event `submit_unresolved`
Emitted by the beacon (`rum.php`) for a WS Form submit that **passed validation but reached no outcome on the page**:
- 15 s timeout after WS Form's `wsf-submit-validate-success` fires with no completion (`&msg=timeout`), or
- `pagehide` unload while a WS Form submit was still pending (`&msg=unload`).

The receiver allowlist already contains `submit_unresolved` (`rum-receiver.php` line 21), so no receiver change was needed.

## Reader accounting (rum.py)
- New `unresolved_views` set populated from `submit_unresolved` rows.
- `unresolved = (unresolved_views ∩ attempted) − submitted − blocked − failed` — each view lands in exactly one bucket.
- `lost = gave_up + failed` is **unchanged**: an unresolved view may still be a lead that arrived server-side (the visitor simply left before the AJAX answer rendered), so it is deliberately kept apart from both `failed` and `lost`.

## Status
Patch applied and verified green: `py_compile` OK, `test_rum.py` 0 failed, `test_signals.py` 0 failed, full `check.sh` ALL GREEN. Pre-deploy data yields `unresolved = 0` (no such rows yet).

## Open follow-ups (not yet done)
1. No test fixture for `unresolved` yet — add one view emitting `submit_attempt` + `submit_unresolved` (msg=unload) asserting `unresolved == 1`, `submitted == 0`, `failed == 0`, `gave_up == 0`.
2. `unresolved` reaches the JSON but is not rendered by `webform_section()` in `perf_exec.py` — the report shows nothing until a row is added to the Webform funnel.

## Files
- `wp-content/plugins/fralenuvole/core/debugger/rum/rum.php` (inline beacon printer; emits `submit_unresolved`)
- `wp-content/plugins/fralenuvole/core/debugger/rum/rum-receiver.php` (allowlist)
- `automations/.agents/skills/kinsta-logs/scripts/rum.py` (reader/funnel aggregation)
- `automations/.agents/skills/kinsta-logs/SKILL.md` (funnel description updated to "submitted / gave up / failed / unresolved")
