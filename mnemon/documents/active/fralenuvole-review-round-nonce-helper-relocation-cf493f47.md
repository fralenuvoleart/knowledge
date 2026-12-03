---
id: "cf493f47-318c-4986-9d24-639ee04613ce"
title: "Fralenuvole review round — nonce helper relocation, canonical prefix, and the rewrite-flush listener (Nov 2026)"
description: "Implementation handoff for the post-P12c review round of the Fralenuvole plugin: tag-validator nonce prefix, nonce helpers moved to a bootstrap-loaded file, outer widget nonce caching, canonical prefix across four install shapes, feed guard, migrate doc cleanup, the update_option_permalink_structure → clear_rewriter_caches listener, the finding that WP core never fires the flush_rewrite_rules action here, two rejected review claims, gate evidence and deploy steps."
status: "active"
created_at: "2026-11-09T14:09:47.365Z"
updated_at: "2026-11-09T14:09:47.365Z"
content_hash: "cb5a59b00cadcc519a7d677e8261e09b73d87051ba761fa6c518137fa0fe9889"
source_paths:
  - "core/rewriter/class-rewriter.php"
  - "includes/helpers/functions-access-control.php"
  - "includes/helpers/functions-action-handlers.php"
  - "core/environment/class-environment-manager.php"
  - "core/translator/field-translator.php"
  - "includes/plugin-lifecycle.php"
  - "docs/CORE-DEBUGGER.md"
  - "docs/PLUGIN-PERMISSIONS.md"
  - "docs/CORE-ENVIRONMENT.md"
session_ids:
  - "734f9fa2-75a8-4aa6-a226-385bf6a3abeb"
memory_body_ids:
  []
---

# Fralenuvole review round — nonce helpers, canonical prefix, flush listener

Follow-up rounds to `f020dd71-8c4b-49f3-af8e-c5f36d79655e` (P7/P9a/P10/P11/P12a–c),
`3afc5c0c-9502-4289-bda6-53f12f1b82e3` (P3/P4), `c27e1a00-f9a3-4830-b4cb-b0b028a780c5` (P0/P1/P2)
and `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect register and plan). Two external reviewers (A and B)
audited that round; all three blockers they raised were real and are fixed here. Paths are relative to
the fralenuvole plugin root. Diff for this round: **31 files, +562/−300**.

## Blockers fixed

### Tag Validator never ran — nonce prefix mismatch
Nonce was minted as `frl_tag-validator` but verified as `tag-validator`, so validation always failed.
`admin/components/class-tag-validator.php` now verifies with `frl_prefix( 'tag-validator' )`, matching
the minting side in `admin/ui/ui-asset-loader.php`.

### Fatal on a frontend request — nonce helpers in an admin-only file
`frl_verify_plugin_action_nonce()` lived in an admin-only file, but the `?frl_action=` dispatcher runs
on the frontend, so any frontend hit fataled with *Call to undefined function*. The five nonce helpers
were moved to `includes/helpers/functions-access-control.php`, which loads at bootstrap. Verified by a
frontend simulation with the admin file absent: helper exists, bad nonce → `false`, good nonce without
caps → `false`, no fatal.

### Outer dashboard widgets still cached nonces
The inner widgets had been uncached, but the wrappers `dashboard-overview`, `environment-overview` and
`widget-admin-actions` are cached for one hour and embed the nonce, so the value was stale. All three
now register with `0, true` (no cache, bypass).

## Should-fix items from the review

| Finding | Fix |
|---|---|
| Tracked meta list deleted in every language | entry keys cleared in all languages; tracking key current-language only; current language always seeded into the clear list |
| Canonical prefix lost on prefix-visible installs | replaced the reviewer's proposed test with a home-URL comparison (below) |
| Single-base canonical missing the feed guard | added `is_canonicalisable_request()` + skip when `cpage > 1` |
| Migrate docs still said "true for everyone" | `docs/CORE-DEBUGGER.md`, `docs/PLUGIN-PERMISSIONS.md`, `docs/CORE-ENVIRONMENT.md` and a code comment in `core/environment/class-environment-manager.php` |

## Canonical prefix — reviewer A's finding accepted, A's patch rejected

A proposed `$lang !== default`. That breaks domain-based multilingual installs, which would get `/ru/`
prefixed onto URLs whose host already carries the language. The shipped test compares the language's
own home URL path with the site path instead:

```php
$lang_is_prefixed = trim( (string) wp_parse_url( frl_get_home_url( $lang ), PHP_URL_PATH ), '/' ) !== $home_path;
```

Verified across all four install shapes:

| Install | Request | Canonical |
|---|---|---|
| hidden default | `/services/` | `/services/` — no loop |
| hidden default | `/fr/services-fr/` | `/fr/services-fr/` |
| visible default | `/services/` | `/en/services/` — 301 restored |
| subdirectory | `/wp/services/` | `/wp/services/` |
| domain-based | `/services-fr/` | `https://fr.x.test/services-fr/` — no bogus prefix |

## Flush chain — the listener the dead chain needed

`core/rewriter/class-rewriter.php:526`, inside the existing `wp_loaded` hook registration:

```php
add_action( 'update_option_permalink_structure', array( self::class, 'clear_rewriter_caches' ), 10, 0 );
```

`accepted_args` is **0**, not 2: the callback takes no parameters, and registering 2 raised a new
PHPStan finding (gate 150 → 151). Back to 150 with 0.

Working chain:

```
button / cron / env_enforce_full
  → frl_flush_rewrite_rules()                    (includes/plugin-lifecycle.php:379)
      → do_action( 'update_option_permalink_structure', $permastruct, $permastruct )
          → Frl_Rewriter::clear_rewriter_caches()
              → frl_cache_clear( 'options' ) + invalidate_rewriter_caches()
              → schedules ONE flush at shutdown
      → do_action( 'permalink_structure_changed', … )   (Polylang et al.)
  → shutdown → flush_rewrite_rules( true )              (rules + .htaccess)
```

The plugin synthesises that hook name itself for its own flush button/cron paths; WordPress' *Settings →
Permalinks* save fires the same option hook, so it takes the same path.

## Environment finding — core never fires `flush_rewrite_rules` here

Grepping all of `wp-includes/` and `wp-admin/` in this WordPress version: `WP_Rewrite::flush_rules()`
calls `refresh_rewrite_rules()` and optionally writes `.htaccess`, but **never** does
`do_action( 'flush_rewrite_rules' )`. Two consequences:

1. A `did_action( 'flush_rewrite_rules' )` guard added during this round was dead code and was removed.
2. The older `add_action( 'flush_rewrite_rules', 'invalidate_rewriter_caches' )` at `:514` is dead in
   this version too — now redundant rather than harmful because the new listener invalidates directly.
   Left in place on purpose: one line, still fires on older cores.

## Reviewer claims deliberately rejected

- **"Option saves no longer invalidate admin UI caches."** Checked the named case: `custom_ab_links` is
  only written through the settings form, and that path still calls `frl_cache_clear( 'options' )` with
  the full dependency cascade (`admin/helpers/functions-admin.php:239`). The invariant is real but has
  no writer today; unconditional `admin`/`adminui` clears would undo the cache-facade fix.
- **"Define a default `FRL_MIGRATE_KEY`."** Refused — a key committed to the repo is not a secret. The
  break-glass stays a `wp-config.php` step, documented in three places.

## Accepted trade-offs

- Duplicate flush on a rare *Settings → Permalinks* save (core flushes synchronously, ours again at
  shutdown; there is no hook to detect core's).
- Safe Mode and meta-translation paths are live but inert until configured: field lists are empty and
  Safe Mode only registers when no multilingual plugin is active (Polylang is active on the sites).
  Residual risk is a non-multilingual site whose blocks legitimately contain `{{…}}`
  (Handlebars/Vue); escape hatches are `FRL_TRANSLATOR_EXCLUDE` or `disable_translator`.

## Gate

| Check | Result |
|---|---|
| `php -l`, all files | clean |
| PHPStan level 5 | 150 → 150, no new findings |
| Phone regression test | 35 passed, 0 failed |
| PHPCS on changed files | 0 errors |
| Harnesses — migrate, ACF, P8, nonce-list, canonical, frontend nonce | all pass |
| Frontend simulation, admin file absent | helper exists, bad nonce → `false`, no fatal |

## Deploy

1. `define( 'FRL_MIGRATE_KEY', '<long random string>' );` in `wp-config.php` on any site using
   `?frlmode=migrate`.
2. Deploy, then click **Flush Rewrite Rules** once — it now does real work.
3. Verify: `/category/<slug>/feed/` → 200; a default-language archive URL → no redirect loop; an ACF
   field on an options page → renders; a settings save touching two rewriter fields → both applied;
   the tag validator → returns results again.
