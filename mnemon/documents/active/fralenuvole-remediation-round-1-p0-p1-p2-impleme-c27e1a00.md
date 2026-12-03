---
id: "c27e1a00-f9a3-4830-b4cb-b0b028a780c5"
title: "Fralenuvole remediation round 1 — P0/P1/P2 implemented, cache-key and WPML findings withdrawn (Nov 2026)"
description: "Implementation handoff and corrections for the Fralenuvole plugin audit: migrate break-glass now key-gated, feed/embed canonical guard, enforcement ignore-list poisoning fixed, with gate evidence; plus withdrawal of the language-prefix and icl_object_id findings and the remaining P9b/P2b/P11 items."
status: "active"
created_at: "2026-11-09T11:07:34.018Z"
updated_at: "2026-11-09T11:07:34.018Z"
content_hash: "7400f86c2ad1cb7843c6ff42d8e2660470dc1e5a426a9e8ead3448f05bc0576f"
source_paths:
  - "includes/helpers/functions-access-control.php"
  - "includes/bootstrap.php"
  - "core/rewriter/features/abstract-base-feature.php"
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "core/rewriter/features/class-cpt-base-removal-feature.php"
  - "core/rewriter/features/class-cpt-archive-base-translation-feature.php"
  - "core/environment/class-environment-monitor.php"
  - "core/environment/class-environment-manager.php"
  - "core/cache/class-cache-manager.php"
session_ids:
  - "edd123cc-69eb-4552-8df0-564ab21459e9"
memory_body_ids:
  []
---

# Fralenuvole remediation, round 1 — what shipped and what was withdrawn

Follow-up to `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect register + P0–P12 plan, written when
nothing was implemented). That document's defect register still describes the pre-fix state; **three
of its items are now implemented** and **two of its findings plus one plan item were withdrawn as
wrong**. Paths are relative to the fralenuvole plugin root.

Diff for this round: 10 files, +90/−11.

## Implemented

### P0 — `?frlmode=migrate` is no longer an unauthenticated break-glass
`includes/helpers/functions-access-control.php:24-45`. Migrate mode grants nothing by URL alone: it
requires `FRL_MIGRATE_KEY` defined in `wp-config.php` and presented as `?frl_key=…`, compared raw
with `hash_equals()`. With the constant absent the request falls through to the normal capability
check, i.e. works only for a logged-in administrator.

Deployment consequence, and the reason this is not silently backwards compatible: every site that
uses `?frlmode=migrate` needs `define( 'FRL_MIGRATE_KEY', '<long random string>' );` added to
`wp-config.php` (never committed to the repo — see the pbservices rule that `wp-config.php` is never
committed). Without it, migrate mode degrades to "admin only".

### P1 — feeds, embeds and robots are no longer canonicalised
`core/rewriter/features/abstract-base-feature.php:158-160` adds one protected helper:

```php
protected function is_canonicalisable_request(): bool {
    return ! is_feed() && ! is_embed() && ! is_robots();
}
```

Applied as an extra guard in all three `maybe_redirect_canonical()` implementations
(`class-taxonomy-base-removal-feature.php:689`, `class-cpt-base-removal-feature.php:549`,
`class-cpt-archive-base-translation-feature.php:192`). Deliberately **not** including `is_404()`:
bailing on 404 would break the legacy-base redirect the feature exists for.

### P2 — enforcement can no longer poison its own ignore list
`core/environment/class-environment-monitor.php:23-33, 79-82` adds a static
`$suppress_tracking` flag with a `suppress_tracking( bool )` setter; `track_plugin_options()` returns
early while it is set. `core/environment/class-environment-manager.php:247-256` sets it around the
applier calls in a `try/finally` so values the configuration itself writes are not recorded as
"manual changes". Manual edits outside enforcement still register in the ignore list.

## Gate evidence

| Check | Result |
|---|---|
| `php -l` across all 165 plugin PHP files | clean |
| PHPStan level 5 | 150 findings before, 150 after — the only delta is an existing "no error to ignore" notice whose line moved 49 → 52 because the new docblock shifted it. No new findings. |
| `tests/phone-pattern-gate-test.php` | 35 passed, 0 failed |
| Functional harness against the real `frl_has_access()` | migrate with no constant / no key → DENIED; constant defined + correct key → GRANTED; constant defined + wrong key → DENIED |
| P1 guard presence | confirmed in all three canonical methods |
| P2 wiring | flag, guard and wrapper confirmed; `Frl_Environment_Monitor` is required at `environment-manager.php:19`, before the manager |

PHPStan comparison notes: the delta must be diffed after normalising line numbers, and `comm` on
unnormalised, unsorted finding lists emits "not in sorted order" warnings and a spurious exit 1 —
sort and strip line numbers first, then compare.

## Withdrawn findings (I was wrong; do not re-report)

### Cache key language prefixing — H2, H3 withdrawn, P6/P9 cancelled
`generate_key()` in `class-cache-manager.php:250-255` already prefixes the six language groups
(`postdata`, `metafields`, `permalinks`, `translations`, `shortcodes`, `blocks`) with
`frl_get_language()`. Groups **not** language-scoped: `staticdata`, `theme`, `html`, `versions`,
`rewriter`, `options`, `environment`, `adminui`, `admin`.

Therefore `[frl_slug]`, `[frl_permalink]`, `[frl_category_link]` (shortcodes group) and
`places_by_lang` (blocks group) were never cross-language colliding.

The real caveat is narrower: the prefix comes from the *request* language, which degrades to the
default (`en`) on REST/AJAX/CLI where Polylang has no current language — documented by the codebase
itself at `class-translation-service.php:213-217`, and callers translating to an explicit language
embed it in the key themselves (`md5( $str . '_' . $language . '_' . $version )`,
`frl_get_post_id_by_slug()` includes `sanitize_key( $lang )`).

What survives, renumbered **P9b**:
- `disambig_page_ . md5( $name )` (`class-cache-manager.php:524`) caches in the **`rewriter`** group,
  which is not language-scoped, while its query is language-filtered → add the language to the key.
- **TR-3 stands and is the systemic issue:** keyed clears go through `generate_key()`, so
  `frl_cache_clear( 'metafields', $key )` deletes only the current language's copy; ru/ar/zh survive
  to TTL. Keyed clears must be language-blind.

### `icl_object_id` — WPML-only claim withdrawn
`polylang/src/modules/wpml/wpml-legacy-api.php:172` defines it, so `get_translation_term_permalink()`
works on Polylang and `'#'` as the unresolved fallback is intended. Residue is latent only:
Polylang's `icl_object_id()` is documented `int|null` while the adapter declares `get_object_id(): int`,
so a null would raise a TypeError.

## Open items and designs agreed

- **P2b (awaiting owner):** a force reset should bypass `environment_ignore_plugins`. The ignore
  list is the most likely cause of "reset does not re-activate/deactivate plugins": every *manual*
  toggle appends the plugin to it and `apply_plugins_activation_status()` then skips it forever until
  "Reset Ignored Plugins" runs. Two other candidate causes, in order: configured plugin path ≠
  installed path (`is_plugin_active()` false → the "already inactive" branch does nothing), and a
  plugin present in *both* the active and inactive lists across layers, which the merge removes from
  both (`class-environment-config.php:222-224`). Diagnostic:
  `wp eval 'var_export([ Frl_Environment_Config::get_domain_config()["plugins"], frl_get_option("environment_ignore_plugins") ]);'`
- **P4 (tag validator):** same-host only — the fetch compares the parsed host against the site host
  (apex/`www` alias) and refuses anything else with a notice, in addition to the nonce.
- **P11 (one-shot rewrite flush):** drop `frl_is_already_running()` from the path; set a
  `$flush_pending` flag, invalidate caches immediately, and run `flush_rewrite_rules( true )` exactly
  once at end of request (`shutdown`, or `wp_loaded` if not yet fired). Acceptance: a form saving three
  `frl_rewriter_*` options produces one flush and rules reflecting all three.
- **Next in order:** P3 (facade forwarding), then P4 (nonces), which P3 exposes.
