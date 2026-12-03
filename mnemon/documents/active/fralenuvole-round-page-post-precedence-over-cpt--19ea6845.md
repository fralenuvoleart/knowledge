---
id: "19ea6845-7c09-4509-84ce-558d25a2c85d"
title: "Fralenuvole round: page/post precedence over CPT base removal, bounded negative-slug index, and the last open rewriter items closed (Nov 2026)"
description: "Implementation handoff closing the deferred rewriter items: CPT-base-removal deferral hook so real pages win, sharded bounded negative-slug cache replacing per-URL 404 keys, archive page/N regex exclusion, nested-term cache-key/ancestor fix, helper relocation out of functions.php, and the CLI command rename forced by PHPStan."
status: "active"
created_at: "2026-11-09T15:38:57.722Z"
updated_at: "2026-11-09T15:38:57.722Z"
content_hash: "5ea7f49f1cd9df0bce6c8fb16106c86570563df79fd59c4911deccaeaaca11bb"
source_paths:
  - "includes/helpers/functions.php"
  - "includes/helpers/functions-class-helpers.php"
  - "includes/bootstrap.php"
  - "core/rewriter/features/abstract-base-feature.php"
  - "core/rewriter/features/class-cpt-base-removal-feature.php"
  - "core/rewriter/features/class-cpt-single-base-translation-feature.php"
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "core/rewriter/cli/class-rewriter-cli.php"
session_ids:
  - "7b5e8056-51e7-424e-8e4b-b5048c0c145e"
memory_body_ids:
  []
---

# Fralenuvole — CPT precedence, bounded negative cache, open items closed

Follow-up to `97568b4e-ef2f-46cb-b998-b08dc873acb6` (migrate-mode access, deferred-writes removal,
and the five deferred rewriter decisions) and `552d829a-22cc-432a-9fdc-7ab4e1798bb1` (hardening
round). This round implements the deferred items instead of re-analysing them. Paths are relative
to the fralenuvole plugin root. Diff: **48 files, +1024/−952**.

## Gate evidence

| Check | Result |
|---|---|
| `php -l`, all touched files | clean |
| PHPStan level 5 | baseline 150 → **146**, no new findings |
| PHPCS (changed files) | **0 errors**, 2 pre-existing warnings (reserved keyword `class`/`static`, two alignment nits) |
| Phone pattern-gate regression | 35/35, failed 0 |
| Negative-index harness | 8 shards, max 39/shard, 301 entries for 300 bot slugs; miss then hit, language-isolated |
| Pagination regex test | `page/N` no longer matched as a slug |

## 1. CPT base removal must not shadow a real page/post

`core/rewriter/features/abstract-base-feature.php` gained an opt-in hook
`should_defer_to_matched_object()` (default `false`); `filter_request()` consults it **before**
merging resolved vars into `query_vars`. `Frl_CPT_Base_Removal_Feature` opts in.

The check runs only when a rewrite actually resolved **and** `query_vars` already holds
`name`/`pagename`, so ordinary CPT requests pay nothing and catch-all URLs return before it. A
colliding page or post keeps its URL; the CPT is not served over it. (Taxonomy base removal reused
the same anchoring approach from `552d829a`.)

## 2. Negative slug cache is bounded, not per-URL

Per-URL negative keys meant one Redis key per 404, so bot traffic could grow the cache without
limit. Replaced with a small sharded index:

- entries live in **8 shards capped at 128 each** → at most **1024 slugs**, 1-hour TTL;
- key is `language|slug`, so an EN miss cannot suppress a RU slug;
- repeated 404 = one cache read and no query; the slug is remembered once;
- positive lookups unchanged (per-slug, 1 day).

Wired into `frl_get_cpt_id_by_slug()`, `frl_get_post_id_by_slug()` and `resolve_multi_cpt_slug()`.

### Trap: `frl_cache_get()`'s third argument is a callback
Signature is `frl_cache_get( $group, $key, ?callable $callback )` — it is **not** a default value.
Passing `array()` to mean "empty default" throws a `TypeError` on every cache miss. The harness
caught this before the gate; the fix was to drop the argument (`includes/helpers/functions.php:528`).

## 3. Helpers moved out of the general function file

Rewriter-flavoured helpers were living in `includes/helpers/functions.php`. Moved next to the cache
facade in `includes/helpers/functions-class-helpers.php`, renamed and switched to the generic
`staticdata` group:

- `frl_negative_slug_bucket` → `frl_cache_negative_bucket`
- `frl_negative_slug_is_cached` → `frl_cache_negative_get`
- `frl_negative_slug_remember` → `frl_cache_negative_remember`

Call sites updated in `functions.php` (×2) and `class-cpt-base-removal-feature.php` (×2). Rule of
thumb that came out of this: rewriter-specific lookups belong beside the cache facade or in the
feature, never in the shared helper file.

## 4. Archive pagination excluded from single-item rules

`core/rewriter/features/class-cpt-single-base-translation-feature.php` — both single-item rewrite
rules and both resolver patterns got a negative lookahead `(?!page/[0-9]+/?$)`:

```php
$rules[ "^{$lang_esc}/{$base_esc}/(?!page/[0-9]+/?$)(.+?)/?$" ] = "…name=\$matches[1]&{$cpt_query_var}=\$matches[1]&lang={$lang}";
```

Verified behaviour: `it/servizi/mio-servizio/` → slug `mio-servizio`; `it/servizi/page/2/`,
`page/12/` and `it/servizi/` no longer match, so the archive handles them. Without the guard,
pagination was resolved as a post slug (`mio-servizio/page/2`).

## 5. Nested terms: cache-key collision and path verification

`frl_get_term_id_by_slug()` in `includes/helpers/functions.php`:

- cache key now hashes the slug (`md5($slug)`), so `a/b` and `ab` no longer collide;
- resolves the **last** path segment via `get_term_by`, then verifies the full parent chain with
  `get_ancestors()`, returning `null` when the path does not match;
- misses recorded in the bounded index above instead of one key per URL.

Single-segment slugs keep the single `get_term_by` call, so the common path costs nothing extra.
Callers: `class-taxonomy-base-removal-feature.php:409` and `:547`.

## 6. CLI command: renamed rather than parented

The rewriter diagnostics live in `core/rewriter/cli/class-rewriter-cli.php`, loaded from
`includes/bootstrap.php` only under `defined( 'WP_CLI' ) && WP_CLI && ! frl_get_option( 'disable_rewriter' )`.

A parent command (`WP_CLI::add_command( 'frl', … )`) added two PHPStan findings
("Call to static method … on an unknown class WP_CLI"), because the analyser never sees WP-CLI.
Took the cheaper route: a single top-level command, `WP_CLI::add_command( 'frl-rewrites', 'Frl_Rewriter_CLI' )`,
so usage is `wp frl-rewrites test` — reachable command, zero new findings. The file keeps the
`if ( ! defined( 'WP_CLI' ) ) { define( 'WP_CLI', false ); }` stub with `@phpstan-ignore-line alwaysFalse`
for the analysis path.

## Still untouched

The `wp-config.php` backup item, explicitly out of scope by user decision.
