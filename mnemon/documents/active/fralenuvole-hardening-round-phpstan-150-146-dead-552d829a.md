---
id: "552d829a-22cc-432a-9fdc-7ab4e1798bb1"
title: "Fralenuvole hardening round — PHPStan 150→146, dead-code removal, unguarded ACF load, and the widget-cache verdict (Nov 2026)"
description: "Implementation handoff for the post-review hardening round of the Fralenuvole plugin: why the dashboard widget-wrapper cache was never caching, the Polylang curlang swap, the ACF load-order fatal, taxonomy base-removal anchoring, Redis Lua escaping, dead-function cleanup, and the decisions left open."
status: "active"
created_at: "2026-11-09T15:13:28.156Z"
updated_at: "2026-11-09T15:13:28.156Z"
content_hash: "0bdd8ca7c214dc6ec57233bb9a2c049254c1ce17cc085411156e04cf5f20ca3a"
source_paths:
  - "modules/acf/acf.php"
  - "modules/acf/acf-shortcodes.php"
  - "core/translator/class-translation-service.php"
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "admin/helpers/functions-admin-ui.php"
  - "includes/helpers/utilities.php"
  - "includes/helpers/functions-action-handlers.php"
  - "admin/helpers/functions-admin-action-handlers.php"
  - "public/shortcodes.php"
  - "public/schema/class-context.php"
session_ids:
  - "c6bb0065-184e-46b9-b3b6-094251c0ee0a"
memory_body_ids:
  []
---

# Fralenuvole hardening round — cache verdict, ACF load order, dead code

Follow-up to `cf493f47-318c-4986-9d24-639ee04613ce` (review round: outer widget nonces uncached),
`3afc5c0c-9502-4289-bda6-53f12f1b82e3` (P3/P4), `c27e1a00-f9a3-4830-b4cb-b0b028a780c5` (P0/P1/P2)
and `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect register). Paths are relative to the fralenuvole
plugin root. Diff: **45 files, +678/−683**.

## Gate evidence

| Check | Result |
|---|---|
| `php -l` on all touched files | clean |
| PHPStan level 5 | baseline 150 → **146**, no new findings |
| PHPCS (changed files) | **0 errors**, 3 pre-existing warnings (reserved keywords `class`/`static`, two alignment nits) |
| Phone pattern-gate regression | 35/35, failed 0 |
| Harnesses: migrate, ACF, P8, nonce list, canonical, frontend nonce, base-strip, Lua | all pass |

## Why the dashboard widget-wrapper cache bought nothing

`frl_ui_render_widget( $id, $content, … )` takes the body **as a parameter**, so PHP evaluates
`frl_environment_display_render()` and the two button builders *before* the cache is consulted. On a hit
the freshly built HTML was discarded and the stored copy returned; the only thing cached was the outer
`<div>` wrapper. A probe of the same shape showed **3 content executions for 3 calls** (miss, hit,
bypass). `admin/components/class-display-environment.php` has no cache around `render()` either — its
single `frl_cache_remember` covers only env state.

So the uncaching in `cf493f47` cost one `<div>` assembly and removed the stale-nonce failure (the wrapper
held the first admin's action nonces). The real win would be moving content generation *inside* the cache
callback — a larger refactor, deliberately not done, and a per-user cache key was offered as the cheap
alternative but not implemented.

## Polylang: there is no `pll_set_current_language()`

`core/translator/class-translation-service.php` (~640–667) needs to register strings in the source
language. The supported route is to swap `PLL()->curlang`:

- `$pll->model->get_language( $source_lang )` resolves the language object;
- assign it to `$pll->curlang`, then restore the previous value in a `finally` block;
- guard with `is_object( $pll )` and `property_exists( $pll, 'curlang' )` — it is a dynamic property on
  `PLL_Admin`/`PLL_Frontend`, and PHPStan level 5 flags raw access ("undefined property"), so the three
  assignments carry `@phpstan-ignore-line` (only where the error actually fires; stray ignores became
  "No error to ignore is reported" findings and were pruned).

## Fatal without ACF — shortcodes loaded above the guard

`modules/acf/acf.php` required `acf-shortcodes.php` unconditionally, above the
`if ( ! function_exists( 'get_field' ) ) { return; }` guard, and the shortcode file calls `get_field()`
unguarded. On a site without ACF that is a fatal. The `require_once` was moved **below** the guard; the
comment now reads that shortcodes needing `id=…` work without ACF, so only the guard placement changed.

## Taxonomy base removal corrupted slugs

A bare `'/base/'` pattern treated the slashes as regex delimiters, stripping the word anywhere. The
pattern now anchors the base as the **first path segment** after an optional active-language prefix,
built with `Frl_Rewriter_Path_Utils::escape_for_regex( $tax_base, '#' )`. Verified:
`/category/my-category-news/` → `/my-category-news/` (was `/my-/-news/`), `/category/category/` →
`/category/`, `/it/category/tech/` → `/it/tech/`.

## Redis Lua cache-key escaping

Keys were not escaped for the Lua script. `%`, `(`, `)` are now escaped: `wp-site:…` → `wp%-site:…`,
`a(b)c` → `a%(b%)c`, `p%q` → `p%%q`.

## Other fixes in the round

- Rewriter option save now calls `frl_schedule_rewrite_flush()` instead of flushing in-request (rules
  were built at `init` from the old option values).
- `$_REQUEST['action']` is guarded with `is_string()` at both dispatch sites (`?action[]=x` no longer
  reaches `str_starts_with()`).
- Plugin list precedence: the active list wins instead of both lists cancelling out.
- `purge_all()` captures its method name **before** the closure (`__METHOD__` inside a closure is
  `{closure:…}`), and the reset flow is down to 2 full purges plus one keyed `all_options` clear, from 3.
- Seeded-option autoload flag survives via an `is_bool()` passthrough; manual-edit ignore lists coerced
  to arrays; `frl_log( …, false )` on the DB-error path stops recursion; `menu_sitemap` and breadcrumb
  cache keys include `class` / object type; schema `home` context tested before `is_singular()`; tab
  position constant resolved lazily; `?bool $single` matches callers.

## Dead code removed

14 undocumented, never-referenced functions deleted — e.g. `frl_tab_get_registered_tabs`,
`frl_extract_domain`, `frl_render_copyable_list_ui`, `frl_wsf_get_submission_data`,
`frl_get_term_translations` (definition removed from `includes/helpers/utilities.php`). Defined-but-
unreferenced count went **20 → 7**; the 7 that remain are documented API, test-only, or AJAX handlers
resolved dynamically by name.

## Deliberately ignored (user instruction, comments added instead of changes)

`wp-config.php.frl` in the web root, the GeoDirectory findings, `render_table_row()` unescaped ("by
design: callers pass trusted admin markup"), and `code-snippets.php` / `widget-stats.php` ("kept on
purpose — not auto-loaded").

## Open, needing a decision

- Archive pagination on translated CPT archives; CPT base removal overriding a same-slug post/page;
  nested terms under base removal; negative slug cache growth; the `frl rewrites` CLI parent command.
- **Deferred writes subsystem**: nothing queues a write, so `process_deferred_writes()` only runs
  `frl_flush_db()` on shutdown and its failure path re-queues then wipes. Recommendation: delete the hook,
  the five helpers and the property, unless a use case appears first.
- The Log-Manager AJAX handlers work today only because same-origin XHR sends a `Referer` containing
  `/wp-admin/`, which makes `frl_is_admin()` / `frl_is_plugin_context()` true. They have no capability or
  nonce check of their own, so relaxing admin detection is not an acceptable fix; suppressing the
  referrer breaks them.
