---
id: "97568b4e-ef2f-46cb-b998-b08dc873acb6"
title: "Fralenuvole round: migrate-mode access fix, deferred-writes removal, lazy widget caching, and five deferred decisions (Nov 2026)"
description: "Implementation handoff for the follow-up Fralenuvole round that fixed migrate-mode access for admins, deleted the deferred-writes subsystem, moved dashboard widget content inside the cache callback with per-user keys, plus an option/trade-off analysis of five deferred rewriter and cache items."
status: "active"
created_at: "2026-11-09T15:24:21.448Z"
updated_at: "2026-11-09T15:24:21.448Z"
content_hash: "2564981a25244af23fa7c58133f379de76a144d2fb5a539626c683a6432f18ae"
source_paths:
  - "includes/helpers/functions-access-control.php"
  - "includes/helpers/functions-class-helpers.php"
  - "includes/main.php"
  - "core/cache/class-cache-manager.php"
  - "admin/ui/class-ui-renderer.php"
  - "admin/helpers/functions-admin-class-helpers-ui.php"
  - "admin/components/class-dashboard.php"
  - "public/shortcodes.php"
session_ids:
  - "d47c9fe9-2e26-4e76-b199-07b48d9187a5"
memory_body_ids:
  []
---

# Fralenuvole — migrate access, deferred writes removed, lazy widget cache

Follow-up to `552d829a-22cc-432a-9fdc-7ab4e1798bb1` (hardening round, where the widget-cache
refactor was explicitly deferred as "the real win"), `cf493f47-318c-4986-9d24-639ee04613ce`
(review round, outer widget nonces uncached), `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect
register) and `f020dd71-8c4b-49f3-af8e-c5f36d79655e`. Paths are relative to the fralenuvole
plugin root. Diff for this round: **46 files, +762/−858**.

## Gate evidence

| Check | Result |
|---|---|
| `php -l`, all touched files | clean |
| PHPStan level 5 | baseline 150 → **146**, no new findings |
| PHPCS (changed files) | **0 errors**, 2 pre-existing warnings (alignment nit, facade file) |
| Phone pattern-gate regression | 35/35, failed 0 |
| Harnesses: migrate access, lazy widget caching | pass (below) |

One PHPCS error surfaced mid-round — `PSR2.Classes.ClassDeclaration.CloseBraceAfterBody` at
`class-cache-manager.php:2158` — caused by the deferred-writes deletion leaving an extra closing
brace at end of class. Fixed and re-linted.

## 1. Migrate mode reachable by administrators without the key

`frl_has_access()` at `includes/helpers/functions-access-control.php:39-43` now short-circuits:

```php
if ( defined( 'FRL_MODE' ) && FRL_MODE === 'migrate'
	&& function_exists( 'current_user_can' ) && current_user_can( 'manage_options' )
) {
	return true;
}
```

`function_exists` guard matters because the same file loads on paths where WP capability
functions are not yet defined. Harness: admin + no key → `GRANTED`; non-admin + no key →
`DENIED`. An earlier harness attempt fataled with `Call to undefined function frl_cache_remember()`
because the cache facade was not loaded in the test bootstrap — a harness artifact, not a bug.

## 2. Deferred-writes subsystem deleted

Removed entirely, no references left anywhere (verified by grep on the removed API names):

- `add_action( 'shutdown', 'frl_cache_process_deferred_writes', 10, 0 )` in `includes/main.php`;
- the four facade helpers `frl_cache_get_deferred_writes`, `frl_cache_clear_deferred_writes`,
  `frl_cache_add_deferred_write`, `frl_cache_process_deferred_writes` in
  `includes/helpers/functions-class-helpers.php`;
- `public static array $deferred_writes` on `Frl_Cache_Manager`, plus the `process_deferred_writes()`
  method, its two reset lines, and the `'deferred'` key in the clear-cache stats array;
- the doc lines that described the subsystem.

Rationale recorded in the checkpoint: the property was public by design because the facade helpers
in `functions-class-helpers.php` were the only external accessors and were guarded by
`frl_cache_is_loaded()`; making it private would have needed getter/setters that add indirection
without gaining safety. With the subsystem gone the point is moot, but the same facade-guard
pattern still applies to the remaining static cache state.

## 3. Lazy widget content — the actual caching win

`Frl_UI_Renderer::render_widget( $id, $content, $title, $class_name, $ttl, $bypass_cache, $group )`
in `admin/ui/class-ui-renderer.php` now accepts an options array carrying `content_cb` (a callable)
and `cache_key_suffix`; the facade `frl_ui_render_widget()` in
`admin/helpers/functions-admin-class-helpers-ui.php:166` passes it through unchanged.

The three dashboard wrappers in `admin/components/class-dashboard.php` (`dashboard-overview`,
`tag-validator-overview`, `environment-overview`, plus `widget-admin-actions`) moved their content
generation **inside** the cache callback and are cached again instead of registering `0, true`.
The cache key gains a per-user suffix because the markup embeds verified per-user action nonces —
a cached copy must never serve one admin's nonce to another.

Why this matters: previously the body was a parameter, so PHP evaluated
`frl_environment_display_render()` and both button builders *before* the cache was consulted; the
stored HTML was returned and the fresh HTML discarded, caching only the outer `<div>`.

Harness result (`admin/ui/class-ui-renderer.php` exercised directly):

```
after 2 cached renders, content built: 1 (expect 1)
after 1 bypass render,   content built: 2 (expect 2)
after another user,      content built: 3 (expect 3)
plain string still works: yes
```

The duplicate-ID warnings in that run came from the stub passing a two-character id (`"w"`) that
`_sanitize_table_id()` reduced further — a harness artifact, not a product defect.

Note: the harness first fataled on `sanitize_key()` being undefined when `_sanitize_table_id()` ran
outside a WordPress load. Stub `sanitize_key` in the harness; do not add a `function_exists` guard in
the renderer for this.

## 4. Five deferred items — options and advice (not implemented)

These were left open deliberately and need a decision before code is written.

### 4.1 Archive pagination on translated CPT archives (`/it/servizi/page/2/` → 404)
Cause: the single-item rule `(.+?)/?$` matches `page/2` as a slug, and the single feature's request
filter runs after the archive's, overwriting its `paged`.

| Option | Pro | Con |
|---|---|---|
| A. Negative lookahead `(?!page/\d+/?$)` on the single rule + `resolve_request` | Small, local, no new hooks | Pattern grows; rule and resolver must stay in sync |
| B. Archive wins: single feature returns `array()` when the archive already resolved | One precedence rule, less regex | Needs a reliable "archive resolved it" flag; order-dependent |
| C. Archive pagination rules in `extra_rules_top` | No regex change | WP rule ordering is append-based; fragile across features |

**Advice: A.** `page/N` can never be a valid CPT slug (WP reserves it). Test on staging with a
paginated translated archive.

### 4.2 CPT base removal overrides a URL WordPress already matched
Cause: `filter_request` resolves from `REQUEST_URI` without asking what WP found, so a post/page
sharing a slug with a `flag`/`jurisdiction` post is silently replaced.

| Option | Pro | Con |
|---|---|---|
| A. Bail when `name`/`pagename` already resolves to a published object | Cheap, one guard, preserves WP's match | A CPT post whose slug equals a page stops resolving at the removed-base URL |
| B. Prefer the CPT only when the CPT base URL was used (inspect matched rule) | Exact semantics | Complex to infer after rewrite; brittle |
| C. Do nothing | Zero risk | Silent wrong content on collisions |

**Advice: A, after choosing the precedence rule.** Today the CPT wins silently; A makes WordPress
win. If the CPT should win instead, add a redirect from the colliding page rather than a silent swap.

### 4.3 Nested terms 404 under base removal
Cause: `frl_get_term_id_by_slug('parent/child')` uses `get_term_by('slug')`, which never matches a
path; the cache key also strips `/`, so `a/b` and `ab` collide.

| Option | Pro | Con |
|---|---|---|
| A. Resolve the last segment with `get_term_by('slug', end($parts))` | Two-line fix | Wrong term on duplicate child slugs under different parents |
| B. Walk the parent chain segment by segment | Correct for hierarchies | More queries on cold cache; needs per-segment caching |
| C. Fix only the cache-key collision (`md5($slug)`) | Removes the wrong-term risk | Nested terms still 404 |

**Advice: C now, B later if nested category paths are actually used.** C removes a real correctness
bug without guessing at behaviour.

### 4.4 Negative slug cache growth
Cause: every miss is cached for a day under a key derived from the request path, so a crawler
filling random URLs grows the cache unboundedly.

| Option | Pro | Con |
|---|---|---|
| A. Cache hits only | No bloat | Repeated 404 probes each hit the DB |
| B. Keep misses with short TTL (~10 min) | Bots stay cheap, real misses recover fast | Slightly more DB work on repeated bad URLs |
| C. Keep as is | Simplest | Unbounded growth under a scan |

**Advice: B.** Positive results keep the one-day TTL; misses get 10 minutes.

### 4.5 WP-CLI `frl rewrites` command
Cause: registered as `frl rewrites` with no parent `frl` command, so it is likely "not a registered
command"; the CLI file also loads when the rewriter is disabled.

| Option | Pro | Con |
|---|---|---|
| A. Register an empty `frl` parent | Keeps the intended name | One more command in the namespace |
| B. Rename to `frl-rewrites` | No parent needed | Changes the command name (docs/scripts) |
| C. Drop the CLI file | Removes dead weight | Loses a debugging tool |

**Advice: A**, plus guard the file load on `disable_rewriter`. Verify first with `wp help frl` — if
it already resolves, only the guard is needed.

## Working practice that paid off here

Verify behaviour with a throwaway PHP harness that stubs only the WP functions the code path
touches (`sanitize_key`, `current_user_can`, cache facade), then run the full gate once at the end:
`php -l` all touched files, PHPStan against the saved baseline, PHPCS on changed files only. Quote
the harness output and the baseline delta rather than asserting success.
