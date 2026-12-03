---
id: "f020dd71-8c4b-49f3-af8e-c5f36d79655e"
title: "Fralenuvole remediation — P7/P9a/P10/P11/P12a–c implemented, gate evidence and deploy notes (Nov 2026)"
description: "Implementation handoff for the later Fralenuvole plugin fixes: ACF translator typing, tag-validator nonce + same-host allowlist, reset purge reduction, wp_after_insert_post signature, service-taxonomy 404 scoping, once-per-request deferred rewrite flush, language-scoped disambig cache key; gate table, deploy steps and the two still-open items (P8, P9b)."
status: "active"
created_at: "2026-11-09T12:10:13.609Z"
updated_at: "2026-11-09T12:10:13.609Z"
content_hash: "6513dc8e1aa35d5478180a22eae74855ca7ebc3040384de56c4142cf96010fd7"
source_paths:
  - "core/translator/field-translator.php"
  - "admin/components/class-tag-validator.php"
  - "assets/js/admin-tag-validator.js"
  - "admin/ui/ui-asset-loader.php"
  - "admin/helpers/functions-admin-action-handlers.php"
  - "modules/pbnova/pbnova.php"
  - "modules/pbs/custom-post-types.php"
  - "core/rewriter/class-rewriter.php"
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "includes/helpers/functions-access-control.php"
session_ids:
  - "86ea46af-337f-42b7-ac3c-1c26b95b2339"
memory_body_ids:
  []
---

# Fralenuvole remediation — P7 through P12c

Follow-up to `3afc5c0c-9502-4289-bda6-53f12f1b82e3` (round 2: P3/P4), `c27e1a00-f9a3-4830-b4cb-b0b028a780c5`
(round 1: P0/P1/P2) and `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect register and P0–P12 plan).
Those documents describe earlier states; this one records what shipped in the later block. Paths are
relative to the fralenuvole plugin root.

Diff for this round: **22 files, +200/−64**. All items below are implemented and syntax-clean; nothing
is left half-applied.

## Implemented

### P7 — ACF handlers accept string object IDs
`core/translator/field-translator.php:194, 235, 355` — `frl_translator_acf_link()`,
`frl_translator_acf_taxonomy()` and `frl_translator_acf_repeater()` take `int|string $post_id` instead
of `int`. ACF passes `'options'`, `'term_45'`, `'user_3'` for options pages, terms and users; a strict
`int` declaration made those throw a `TypeError`. Verified with a 12-case harness (3 handlers × 4 ID
shapes: `'options'`, `'term_45'`, `'user_3'`, `12`) — all OK; the string shapes threw before.

### P10 — tag validator: nonce + same-host only
`admin/ui/ui-asset-loader.php` localises `nonce => frl_create_nonce( 'tag-validator' )`;
`assets/js/admin-tag-validator.js:46-52` posts it; `admin/components/class-tag-validator.php`
verifies it in `render()` (`wp_verify_nonce( $nonce, 'tag-validator' )` at ~:1346) and gates the
target through a new `is_allowed_target_url()` at ~:1316, which requires the submitted URL to be on
the site's own host. The GET trigger was removed: validation runs only on an explicit POST, so a
passive dashboard load no longer fetches anything. Rationale: the component fetched an
arbitrary admin-supplied URL server-side, which is both an SSRF surface and a cache-poisoning vector.

### P11 — one fewer full purge in `reset_plugin`
`admin/helpers/functions-admin-action-handlers.php:519-524` — the closing step drops the redundant
keyspace-wide `frl_cache_clear( 'all' )` and keeps the `options` cascade (the only group whose values
changed in steps 5–6) plus the existing `frl_flush_db()` / `frl_flush_rewrite_rules()`. Full
`'all'` purges in that path: 3 → 2. The remaining ones sit before the environment/debug apply and are
deliberate.

### P12a — `wp_after_insert_post` hook was dead
`modules/pbnova/pbnova.php:31-36, 76-79` — registered with 4 accepted args and the real signature
`frl_pbnova__acf_update_has_content( $post, $update, $post_before )`, normalising `$post` through
`get_post()` when it arrives as an int. The callback's "content unchanged → skip" branch had never
run, so every save re-scanned the whole post body.

### P12b — service-taxonomy 404 only on the main query
`modules/pbs/custom-post-types.php:432` — `frl_pbs_kill_taxonomy_archives()` now returns early unless
`$query->is_main_query()`. Without it, secondary queries and REST requests for
`service_category`/`service_tag` came back empty because the hook set 404 on every `WP_Query`.

### P12c — rewrite flush once per request, deferred to shutdown
`core/rewriter/class-rewriter.php:425-450` — `clear_rewriter_caches()` keeps the option-cache clear
and invalidation inside the `frl_is_already_running()` guard, then schedules `flush_rewrite_rules( true )`
on `shutdown` (priority 0) through a `static $flush_scheduled` latch. Rationale: a settings form saves
several `frl_rewriter_*` options in one request, and flushing on the first `update_option_*` persisted
rules generated from a partially-saved option set. One flush per request also means one
third-party notification instead of one per field.

### P9a — `disambig_page_*` cache key is language-scoped
`core/rewriter/features/class-taxonomy-base-removal-feature.php:520-529` — the key gains the current
language even though the `rewriter` cache group itself is not language-prefixed, because the query
inside (does a post with this `name` exist?) is language-dependent and the cached false negative
leaked across languages.

## Gate

| Check | Result |
|---|---|
| `php -l`, all 165 plugin PHP files | clean |
| PHPStan level 5 | 150 → 150; only three pre-existing line shifts in ignore lists (`functions-admin-ui.php:549`, `bootstrap.php:50`, `functions-action-handlers.php:106`) |
| Phone regression test | 35 passed, 0 failed |
| ACF harness (3 handlers × 4 ID shapes) | 12/12 OK |
| Canonical harness (7 URL shapes) | 7/7 |
| Nonce tier list | `LIST OK (9 actions)` |
| Migrate gate | `DENIED` / `GRANTED` / `DENIED` |

## Deploy notes

1. Flush rewrite rules once (`wp rewrite flush` or the plugin button) — the P5 reordering and P12c only
   take effect after a flush.
2. `define( 'FRL_MIGRATE_KEY', '<random>' );` in `wp-config.php` on every site that uses
   `?frlmode=migrate` (never committed — see the pbservices rule).
3. Verify on staging: `/category/<slug>/feed/` returns 200; a default-language archive URL does not
   loop; an ACF field on an options page renders instead of throwing.

## Still open

- **P8 — translator dead layer, needs a decision.** Post/term/user meta translation never runs because
  WP passes `null` as the filter's first argument and the guard bails on it; Safe Mode therefore can
  never execute. Two options: remove both, or redesign so the filter fetches the meta itself instead of
  expecting a value. The second is a design change, not a patch.
- **P9b — menu/navigation cache clears one language only.** `frl_clear_navigation_cache()` and
  `frl_clear_menu_cache()` clear a single language key while the `permalinks` group is
  language-prefixed, so menu edits can stay stale for up to a day on non-default languages. Needs an
  all-languages variant of `clear_keys()`.

A diagnostic also confirmed the merged environment config and the ignore list were both correct, which
pointed at a cached config as the cause of the originally reported environment behaviour. The
plugin active/inactive thread was dropped at the user's request and is not part of this record.
