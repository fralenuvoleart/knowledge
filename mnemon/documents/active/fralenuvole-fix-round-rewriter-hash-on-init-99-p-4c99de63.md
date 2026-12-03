---
id: "4c99de63-c250-4b15-91b1-3c4bc0fe15ea"
title: "Fralenuvole fix round — rewriter hash on init/99, pending-flush recovery, language-delete meta purge, PHPStan return-type gate (Nov 2026)"
description: "Implementation handoff resolving the four open findings from the 5.8.8→5.8.9 regression review (b3a43225): single init/99 slug-hash comparison, pending flush recorded on early deferral, delete_term purge of the metafields group, duplicate activation flush removed, broad PHPStan return-type ignore dropped. Includes measured verification output, gate exit codes, and the two deploy watch items."
status: "active"
created_at: "2026-11-10T08:14:43.148Z"
updated_at: "2026-11-10T08:14:43.148Z"
content_hash: "8f699af153d2f317f3d7a7a7eb3b1d190632bcbaf0d7a02839ab4b0af37786bd"
source_paths:
  - "core/rewriter/class-rewriter.php"
  - "core/rewriter/class-rewriter-path-utils.php"
  - "includes/plugin-lifecycle.php"
  - "core/cache/cache-cleanup.php"
  - "core/cache/class-cache-manager.php"
  - "includes/helpers/functions-class-helpers.php"
  - ".dev/phpstan.neon"
session_ids:
  - "aa1ebacf-934b-4253-916f-acc655164e80"
memory_body_ids:
  []
---

# Fralenuvole — fix round for the 5.8.8 → 5.8.9 review findings

Resolves the open findings in `b3a43225-dd31-4f86-ae84-09c39ebae6e8` (regression review of the plugin
net diff 196b86b → 9759a13). Seven files changed, nothing committed; the live site still runs 5.8.8, so
none of this is deployed. Paths are relative to the plugin root
(`~/code/pbservices/wp-content/plugins/fralenuvole/`).

## Root cause of the rewriter finding

`registered_post_type` / `registered_taxonomy` fire once per registration, so the slug-hash comparison
ran against a *partial* registry. WordPress fills `rewrite['slug']` from the post-type name when the
rewrite array omits it, so each call saw a different registry, concluded "changed", wrote the hash and
bumped the exclusion version. Result on this site: 8 registrations per request, ~16 `UPDATE` + 8
`DELETE` queries per request, and the `exclusion_patterns_v{version}` cache key never hit, forcing the
per-request `get_pages()` fallback.

## Fixes

| Finding | Fix | Rationale |
|---|---|---|
| Per-registration hash writes | `core/rewriter/class-rewriter.php:516` replaced both per-registration callbacks with **one** `init`/99 callback to `Frl_Rewriter_Path_Utils::refresh_registered_slugs_hash()`; runs immediately if `did_action( 'init' )` is already true | Fires after every post type/taxonomy registered, before the rewriter features build rules at init/115+, so one autoloaded read + one hash compare per request and **zero steady-state writes** |
| "Flush Rewrite Rules" action never flushed | `includes/plugin-lifecycle.php:392` — the too-early branch of `frl_flush_rewrite_rules()` now also calls `frl_request_rewrite_flush()` | The admin dispatcher redirects and exits on init/12, before `wp_loaded`; the pending flag is consumed by the next admin/cron request and covered by the cron fallback. No synchronous flush added at init |
| Translatable-meta caches survive language deletion | `core/cache/cache-cleanup.php:279` — new `delete_term` handler `frl_clear_metafields_on_language_delete()` purges the `metafields` group when `$taxonomy === 'language'` | A deleted language's tracking list and values live under its own key, unreachable once inactive. Zero per-request cost; one full group purge on a rare admin action clears every language's stale entries |
| Double rule regeneration on activation | `includes/plugin-lifecycle.php:49` — dropped the legacy `frl_schedule_rewrite_flush()` call, kept `frl_request_rewrite_flush()` | The latter already schedules its own cron fallback, so both events would flush twice |
| PHPStan ignoring return-type faults | `.dev/phpstan.neon` — removed `#Function .* should return .* but returns .*#` | It hid exactly one real defect: wrong array-shape docblocks (`WordpPress` typo, stale `array{}`) on `includes/helpers/functions-class-helpers.php:214` and `core/cache/class-cache-manager.php:702`; both corrected. Note the PHPCS `WordPress.WP.CapitalPDangit` sniff independently catches the misspelling — the docblock spelling must match the real array key |

`core/rewriter/class-rewriter-path-utils.php:283` docblock updated to state the once-per-request
contract (one autoloaded read + one hash compare, no option writes unless the slug set actually changed),
replacing the now-false "fires on every request" text.

## Verification (real repo functions, WordPress stubbed)

```
# 1 — invalidation: one compare, no writes unless the set changes
steady request: writes=0 version=10
next request:   writes=0 version=10
new CPT added:  writes=2 version=11
after change:   writes=0 version=11

# 2 — lost flush recovered on the next request, never doubled
req1 early: flushes=0 pending=true cron=frl_flush_pending_rewrite_rules
req2 admin: flushes=1 pending=false
req3 early+wp_loaded: flushes=2 pending=false   (one new flush)
req4 frontend: flushes=2                        (no new flush)

# 3 — language delete purges, other taxonomies untouched
clears: [["metafields",null,true]]
```

Behaviour that had to stay unchanged also re-passed: taxonomy base transform against the live URL shape
(translated-prefix and plain permalink forms), the schema-context matrix (front page, language root,
posts page, category archive, CPT archive, search, 404, plain page), single-CPT feed/embed/comment-page
rules with `disable_comments`, and per-language tracked-meta clearing (including a key list left under a
removed language).

## Gates (final, after the fixes)

| Command | Exit | Output |
|---|---|---|
| `php -l` over the tree | 0 | 168 files, no syntax errors |
| `phpstan analyse -c .dev/phpstan.neon --memory-limit=2G` | 0 | `[OK] No errors`, with the broad ignore removed |
| `phpcs --standard=phpcs.xml` | 0 | 157/157 files, no errors (one `CapitalPDangit` warning fixed in the docblock) |

`git status` shows only the seven modified files and no stray temporary PHPStan config.

## Deploy watch items

1. `_frl_rewriter_excl_version` must stay constant across consecutive frontend requests (the probe for
   the init/99 fix).
2. The admin "Flush Rewrite Rules" button must actually rewrite the `rewrite_rules` option after the
   redirect (the probe for the pending-flush fix).
