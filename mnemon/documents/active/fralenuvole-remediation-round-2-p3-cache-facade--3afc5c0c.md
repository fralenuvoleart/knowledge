---
id: "3afc5c0c-9502-4289-bda6-53f12f1b82e3"
title: "Fralenuvole remediation round 2 — P3 cache-facade forwarding and P4 scoped nonce enforcement (Nov 2026)"
description: "Round-2 implementation handoff for the Fralenuvole plugin: cache-facade argument forwarding, scoped nonce enforcement with the admin-bar exclusion rationale, widget uncaching, comment trim, and gate evidence; open P5/P6."
status: "active"
created_at: "2026-11-09T11:16:48.160Z"
updated_at: "2026-11-09T11:16:48.160Z"
content_hash: "022342c7514454a6c84d3ac17e482e0422edfcfb209a4cfd96f66e4d203109ac"
source_paths:
  - "includes/helpers/functions-class-helpers.php"
  - "includes/helpers/functions-action-handlers.php"
  - "admin/helpers/functions-admin-ui.php"
  - "admin/components/class-display-environment.php"
  - "core/cache/class-cache-manager.php"
  - "admin/helpers/functions-admin.php"
  - "includes/helpers/functions-options.php"
  - "includes/helpers/functions.php"
  - "core/environment/class-environment-monitor.php"
  - "core/environment/class-environment-manager.php"
session_ids:
  - "b0f556f6-27c2-4a0e-abd3-a92b5db3a3a3"
memory_body_ids:
  []
---

# Fralenuvole remediation, round 2 — P3 and P4

Follow-up to `c27e1a00-f9a3-4830-b4cb-b0b028a780c5` (round 1: P0/P1/P2) and
`6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect register and P0–P12 plan). This round also trimmed
comment noise across the round-1 edits. Paths are relative to the fralenuvole plugin root.

Diff: 14 files, +103/−24.

## Comment trim
Eight places reduced to one or two lines each (bootstrap mode list, migrate gate,
`is_canonicalisable_request()`, `$suppress_tracking`, the manager call site, wp-config debug,
asset-loader scope). Net comment lines ~40 → 12. Two user-authored "by design" notes were left
untouched — do not delete those in later passes.

## P3 — `frl_cache_clear()` no longer widens keyed clears
`includes/helpers/functions-class-helpers.php:193`:

```php
if ( $key === null && $include_dependencies && isset( $orchestrated_groups[ $group ] ) ) {
```

Rationale: the `Frl_Cache_Operations` definitions (`clear_all`, `clear_light`, `clear_options`,
`clear_rewriter`) take no arguments, so any call routed through them silently became a whole-group
plus-dependencies flush. A keyed or dependency-free clear now goes straight to
`Frl_Cache_Manager::clear_group_with_dependencies( $group, $key, $include_dependencies )`.

Caller audit (all 14 sites):
- 10 full-group calls keep the orchestrated path — notably `admin/helpers/functions-admin.php:238`,
  the settings-save path that must keep the dependency cascade.
- 4 keyed calls are now key-scoped: `includes/helpers/functions-options.php:131,798,836`
  (`options`/`all_options`) and `includes/helpers/functions.php:159` (`admin`/`$cache_key`).
- `reset_options_caches()` still runs for keyed `options` clears: the block sits outside the
  key/group branch (`core/cache/class-cache-manager.php` ~1253), so no request-static staleness.

## P4 — nonce enforcement, deliberately scoped
`includes/helpers/functions-action-handlers.php`: `frl_actions_requiring_nonce()` returns the list of
destructive actions and is filterable by the same name. `frl_process_plugin_actions()` rejects a
missing or invalid nonce **before** dispatch with a notice plus redirect (a `static
$is_processing` re-entry guard also prevents double dispatch).

The 9 enforced actions are the destructive ones; the four cache-purge actions reachable from the
admin bar — `clear_cache_light`, `clear_cache_all`, `clear_scripts_tags`, `clear_shortcodes` — are
deliberately **excluded**, because those links carry no nonce and adding the check would break them.
Enforcing them requires changing the admin-bar URLs, not the dispatcher.

Two widgets were made uncached instead of being given per-user cache keys:
- `admin/helpers/functions-admin-ui.php:226` — `admin-action-buttons` (holds 6 of the 9 enforced buttons)
- `admin/components/class-display-environment.php:179` — `env-mu-plugins` (MU sync/delete buttons)

Reason: the widget cache is shared, so a cached copy served one administrator's nonce to another and
the verified buttons failed. Both render a handful of buttons and do no DB work, so the cost is
negligible; this also preserves the existing "header caching by design" decision rather than adding a
per-user key scheme.

## Gate evidence
| Check | Result |
|---|---|
| `php -l`, all 165 files | clean |
| PHPStan level 5 | 150 before, 150 after — only three existing notices moved lines |
| `tests/phone-pattern-gate-test.php` | 35 passed, 0 failed |
| Nonce tier list harness | 9 actions required, all 7 cache actions excluded |
| Migrate gate harness | DENIED without key / GRANTED with correct key / DENIED with wrong key |
| Full-group callers still orchestrated | 10/10 confirmed |

## Still open after this round
- **P5** — rewrite-rule order: the generic single rule must be registered last; this is the rules-level
  counterpart to the two runtime guards (feed/embed/robots), see round 1.
- **P6** — archive canonical built from the request instead of a hard-coded `/{lang}/`.
- Plugin active/inactive symptom: awaiting a `wp eval` result from the site before choosing a cause.
- Undecided: whether force-reset should bypass the environment ignore list.

`FRL_MIGRATE_KEY` deployment consequence is unchanged and documented in round 1 — it still needs a
`define()` in `wp-config.php` on any site using `?frlmode=migrate`.
