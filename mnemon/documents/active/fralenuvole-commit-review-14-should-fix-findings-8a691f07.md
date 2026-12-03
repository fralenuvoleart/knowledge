---
id: "8a691f07-7e6d-4f80-9649-8ede5f9f3711"
title: "Fralenuvole commit review — 14 should-fix findings (S1–S14), behaviour changes and unverified items (Nov 2026)"
description: "Open-findings register from a read-only multi-agent review of the large Fralenuvole plugin commit (cache, environment, rewriter, shortcodes, admin UI): gate results, should-fix S1–S14 with smallest fixes, behaviour changes, nits, and what could not be verified."
status: "active"
created_at: "2026-11-10T01:57:48.235Z"
updated_at: "2026-11-10T01:57:48.235Z"
content_hash: "65bdfb76b0d60985c5f731e0fe22da89d8f91b63682738dd75d7c24e1b154a67"
source_paths:
  - "core/cache/cache-cleanup.php"
  - "core/environment/class-environment-config.php"
  - "core/rewriter/class-rewriter.php"
  - "public/shortcodes.php"
  - "public/schema/class-context.php"
  - "admin/components/class-tag-validator.php"
  - "admin/ui/ui-asset-loader.php"
  - "admin/components/class-dashboard.php"
session_ids:
  - "1ea77a5e-f5ef-429a-a7e6-ec922f490d47"
memory_body_ids:
  []
---

# Fralenuvole commit review — open findings register

Follow-up to `552d829a-22cc-432a-9fdc-7ab4e1798bb1` (hardening round), `cf493f47-318c-4986-9d24-639ee04613ce` (review round) and `c27e1a00-f9a3-4830-b4cb-b0b028a780c5` (remediation round 1). Paths are relative to the fralenuvole plugin root. Method: five parallel reviewers reading code plus small PHP/Lua snippets; no WordPress runtime, DB or browser. Nothing was changed in code. Result: **no blockers, 14 should-fix, ~25 nits**. None of the 19 symbols the commit deleted is still referenced (grepped in the pbservices tree only, not fralenuvole.art or sibling sites).

## Gate
- `php -l` clean; phpstan exit 0.
- phpcs: 2 errors, both in files the commit did not touch: `public/schema/definitions/CollectionPage.php:18` (trailing blank lines), `modules/acf/acf-shortcodes.php:61,64` (indentation). Warnings: `class-display-docs.php:88-90`, `functions-admin-class-helpers-ui.php:31` (`$class`/`$static` parameter names).

## Should-fix (S) — failure and smallest fix
| # | Where | Problem | Fix |
|---|---|---|---|
| S1 | `core/environment/class-environment-config.php:221-223` | "Active wins": an instance's `inactive`/`inactive_add` can no longer disable a plugin a lower layer lists active (verified with real merge; only fralenuvole.art and master change — Query Monitor, accepted) | log conflict; document that disabling needs an instance-level `active` override |
| S2 | `core/cache/cache-cleanup.php:418-432` | tracked-meta list read under current language only but written per language; other-language-only keys never cleared; new comment is backwards | read list under every language, clear the union |
| S3 | `core/cache/cache-cleanup.php:75-95` | once-per-translation-group guard sits before `frl_clear_tracked_meta_cache()`; only first sibling cleared (pre-existing) | dedupe version/permalink purge per group, clear tracked meta per `$post_id` |
| S4 | `public/schema/class-context.php:42-49` | `is_home()` now before `is_singular()`; Polylang `page_on_front_query` sets `is_singular`/`is_page` on `/en/` but never clears `is_home` → CollectionPage JSON-LD instead of page schema. Unconfirmed live | put `is_singular()` first again |
| S5 | `public/shortcodes.php:274-280` `frl_shortcode_langswitcher` | cache key = `get_queried_object_id()` only: term/post same ID collide; ID 0 views (search/404/date/author) share a key → wrong hreflang | add object kind; hash URL or skip cache for ID 0 |
| S6 | `public/shortcodes.php:926-936` `frl_shortcode_permalink` | key uses `post_name` not ID | key on post ID |
| S7 | `public/shortcodes.php:206` `frl_shortcode_readtime` | `words_per_min=0` → DivisionByZeroError; `str_word_count()` returns 0 for Cyrillic/Georgian (ru/ka always "1 min") | `max(1, …)` and `preg_match_all('/\p{L}+/u')` |
| S8 | `public/shortcodes.php:1160-1164` breadcrumbs | `t/p/o` prefix added but `_v` still reads post-meta version of same-ID post; term edit doesn't invalidate; `shortcodes` group lives 1 week | for terms drop `_v`, clear `shortcodes` in `frl_clear_term_permalink_cache` |
| S9 | `admin/components/class-tag-validator.php:1070-1082` | `tag-validator-error` and `validation-summary` fixed key + 1h cache: second URL shows first URL's error (reproduced with stub cache) | pass `0, true` like sibling calls |
| S10 | `admin/ui/ui-asset-loader.php:304` | `wp_add_inline_script('frl-admin-ui-js', …)` targets unregistered handle (`frl_enqueue_scripts()` strips `-js`, real handle `frl-admin-ui`); CodeMirror for `*_html` textareas silently dropped | use `FRL_PREFIX . '-admin-ui'` — but fixing turns the editors on; decide first |
| S11 | `admin/components/class-dashboard.php:36-110` + `ui-admin-settings.php:38` | without persistent object cache, nonce-bearing dashboard HTML cached 10 min per user/session; transient preload of `adminui` ignores expiry → stale nonces ("Security check failed") | skip expired rows in preload or drop `adminui` from preload |
| S12 | `core/rewriter/class-rewriter.php:526, 540-542` | after permalink change / Polylang language add/update/default change the shutdown flush persists rules built at init from old state | route `pll_*` and `permalink_structure` hooks through the cron flush |
| S13 | `core/rewriter/features/abstract-base-feature.php:170-185`, `class-cpt-base-removal-feature.php:87` | `should_defer_to_matched_object` queries `post_type 'any'` (doc says page or post); own-CPT post can match and skip rescue (fallback paths only) | query `post` only, exclude `$this->cpt_slugs` |
| S14 | `class-rewriter.php:494` → `plugin-lifecycle.php:394` | any `frl_rewriter_*` setting save now flushes ~15 s later via cron; `DISABLE_WP_CRON` true on pbservices (`wp-config.php:97`) | also flush at shutdown on admin settings save, cron as fallback |

## Behaviour changes in the commit worth knowing
- `frl_translator_should_skip_translation` was dead (`null === $value` always skipped); meta translation now runs on every matching frontend meta read.
- Safe Mode `render_block` strip of `{{ }}` / `## ##` now runs with no multilingual plugin.
- `frl_get_term_id_by_slug` resolves parent/child paths and rejects wrong parents.
- `purge_all()` second purge in one request now runs (before it silently returned `array()`).
- Environment manual-edit tracking works for the first time (seeded `''` made `is_array('')` false); any admin save changing a config-managed option adds it to the ignore list, so enforcement stops managing it.
- `frl_cache_clear` with a key or `include_dependencies=false` skips the group cascade.
- Redis group flush: old Lua escape regex escaped nothing; tested with real `lua`: a salt like `my-site.salt` matched nothing before, matches now (old flushes deleted nothing but marked groups flushed).
- `frl_normalize_autoload()` passes booleans through (options created from `true` defaults now autoload).
- Single-CPT rewrite rule order changed (`/foo/feed/` hits feed rule first).
- `pbnova.php` hook args were shifted by one; "content unchanged, skip" branch now runs, so stale `has_content` no longer self-heals on re-save.
- `[frl_acf_calculated]` unregistered when ACF absent (literal text instead of fatal).
- Tag validator ignores GET `?frl_tag_validator_url=`.
- `reset_plugin` final step clears only `options/all_options`.
- Nonce gate on `?frl_action=` now covers 9 actions; nonce helpers moved unchanged to `functions-access-control.php`.
- WP-CLI file skipped when `disable_rewriter` on; command renamed `frl-rewrites` (docs/CORE-REWRITER.md:195-196 still say `wp frl rewriter status/flush`).

## Notable nits
N1 empty option set cached 1 week after DB error (`functions-options.php:322-326`); N2 `frl_safe_redirect` TypeError on `?frl_action[]=x`; N3 wrong comment at `functions-admin-action-handlers.php:519-523`; N5 dead `IGNORE_*` cache writes in environment monitor; N7 `wp_menu_{id}` never written, `set_multi()` has no callers; N8 ACF purge priority 20 vs recompute 999; N9 menu-sitemap key collisions, ASCII `strtolower`; N11 page-slug exclusion caches ignore version bump; N12 negative-slug index "1h TTL" never checked; N13 taxonomy base removal strips only one leading static segment; N14 wsform `date_added` UTC vs site-local range; N16 comments claim immediate/"exactly once" flush though deferred, `force_rules_refresh()` and `Coordinator::force_refresh()` have no callers; N18 stale docs (`docs/PLUGIN-PERMISSIONS.md`, `CORE-CACHE.md`, `CORE-ENVIRONMENT.md`, `CORE-REWRITER.md`); N20 dead code (`get_current_readable_error_level()`, `render_section_header()`, `render_header_with_action()`, unused CSS, unused `$home_url_host`/`$url_host`).

## Not verified (needs live site / runtime)
S4 (`show_on_front=page` + Polylang `redirect_lang`/`hide_default`), S5 real `pll_the_languages(raw)` output, S11 persistent object cache presence (Kinsta Redis skips the transient path), S14 real cron interval, Polylang domain-per-language, Redis SCAN/UNLINK on Kinsta drop-in, 1-hour `environment` cache after deploy, ACF paths (ACF not installed in tree), dashboard buttons end to end, `wp frl-rewrites test` under WP-CLI, sibling sites' use of removed symbols. Fourteen files were read only in part (parts of `functions-options.php`, `functions.php`, `utilities.php`, `class-tag-validator.php`, `class-ui-renderer.php`, `functions-admin-ui.php`, `field-translator.php`, etc.).
