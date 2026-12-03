---
id: "5f33574e-c477-4316-a05b-71cd20b9b570"
title: "Fralenuvole beacon debugger — hardening fixes and js_error schema change (Nov 2026)"
description: "Code-level hardening of the beacon.php/beacon-receiver.php debug pair: js_error event with 3 appended columns, UTF-8-safe truncation without mbstring, surrogate-pair-safe JS cutting, resource-error filtering, and why auto-rotation was reverted."
status: "active"
created_at: "2026-11-15T03:45:09.059Z"
updated_at: "2026-11-15T03:45:09.059Z"
content_hash: "6a92ad278094a307859cc6b25a2a133f363acf95307970525521cac27407105e"
source_paths:
  []
session_ids:
  - "d4494dae-eec2-43a7-b944-075cc0357acc"
memory_body_ids:
  []
---

# Fralenuvole beacon debugger — hardening fixes + `js_error` event

Follow-up to the beacon RUM schema/findings record `0c610373-6850-42b8-a197-f3d43f2bccfc`. This records the code-level hardening applied to the debug pair after a review round found the first fix attempt sloppy (JS surrogate-pair URIError, `.old` rotation leak/data loss, unguarded `mb_substr` dependency).

Files: `wp-content/plugins/fralenuvole/core/debug/beacon.php`, `core/debug/beacon-receiver.php`, `docs/CORE-DEBUGGER.md`.

## Schema change
- New event `js_error` appends 3 columns **at the end** (after `reference_id`): `msg`, `src`, `line`.
- The first 16 columns are unchanged in name and position, so analysis that reads by header name or first-16 position is unaffected.
- `docs/CORE-DEBUGGER.md` is the named column authority.

## JS handler invariants (`beacon.php`, inline script)
- Cut by **code points**, not UTF-16 units: `cut = function(s,n){return Array.from(s).slice(0,n).join("")}`. Naive `.slice()` can split a surrogate pair, and `encodeURIComponent` throws `URIError` on a lone surrogate — which would drop the real error, already burn the shared budget via `er++`, and log a self-inflicted error row.
- First guard: `if(!e.message||er>=5)return;` — filters resource-load errors (a plain `Event` has no `message`, so broken `<img>/<script>/<link>` never writes a row) and caps JS errors at 5 per view (`er` is a shared budget by design).

## PHP receiver (`beacon-receiver.php`)
- `frl_beacon_utf8_cut($value,$max)` is the UTF-8-safe truncation helper with **no mbstring dependency**: always truncate, then back off byte-by-byte until `preg_match('//u', $cut)` confirms valid UTF-8 (at most ~3 iterations). It validates unconditionally — no early return for short-but-malformed input.
- `frl_beacon_clean()` (pre-existing) uses `substr` after sanitising with `preg_replace('/[^\w\-\/\.%]/',…)`.
- Hard cap 20 MB/day per file; the 30-day prune glob is `beacon-*.tsv` only, so a `.old` suffix escapes both.

## Removed: auto-rotation
Header-mismatch rotation was reverted because it (a) leaked `.old` files that the prune glob and 20 MB cap never match, (b) silently overwrote a previous `.old` on a second rotation, and (c) had an unguarded read-check-rename race. Transition is now documented, not code-fixed: on deploy day the current file keeps its 16-column header while new rows have 19 fields, resolving on the next UTC day. The clean zero-mixed-files option is a manual rename/delete of today's file at deploy.

## Log facts
- Location: `uploads/fralenuvole/logs/beacon-YYYY-MM-DD.tsv` (folder from `frl_get_uploads_location('logs')`).
- Receiver is standalone PHP (no WordPress load), answers `204`, appends one line per event; `'x'` fopen writes the header exactly once.
